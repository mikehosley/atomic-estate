import copy
import json
import pathlib
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
import claim_transaction as tx
import engine
from test_engine import fixture

MID = "ATMSG-TEST-0001"
NOW = "2026-12-19T00:00:00Z"
END = "2026-12-19T01:00:00Z"

def claim(q, w):
    return engine.transition(q,w,MID,"LEASED","ai-worker",q["revision"],occurred_at=NOW,lease_expires_at=END)

class ClaimFenceTests(unittest.TestCase):
    def test_future_task_and_attempt_limit(self):
        w,q=fixture()
        q["messages"][0]["not_before"]=END
        with self.assertRaisesRegex(ValueError,"not yet eligible"): claim(q,w)
        q["messages"][0]["not_before"]=NOW
        q["messages"][0]["attempt_count"]=3
        with self.assertRaisesRegex(ValueError,"attempt limit"): claim(q,w)

    def test_expired_or_wrong_claim_cannot_complete(self):
        w,q=fixture(); leased,event=claim(q,w)
        token=event["claim_id"]
        for actor,stamp,claim_id in [("operator",NOW,token),("ai-worker",END,token),("ai-worker",NOW,"f"*32),("ai-worker",NOW,None)]:
            with self.subTest(actor=actor,stamp=stamp,claim_id=claim_id):
                with self.assertRaises(ValueError):
                    engine.transition(leased,w,MID,"ACKNOWLEDGED",actor,1,occurred_at=stamp,claim_id=claim_id,evidence_ref="commit:abc")
        done,ack=engine.transition(leased,w,MID,"ACKNOWLEDGED","ai-worker",1,occurred_at=NOW,claim_id=token,evidence_ref="commit:abc")
        self.assertEqual(done["messages"][0]["status"],"ACKNOWLEDGED")
        self.assertEqual(ack["claim_id"],token)
        self.assertEqual(engine.validate(done,w,[event,ack],leased,[event]),[])

    def test_expiry_recovery_and_new_fence(self):
        w,q=fixture(); w["workers"][0]["allowed_transitions"].append("RETRY_WAIT")
        leased,event=claim(q,w); token=event["claim_id"]
        retry_at="2026-12-19T01:01:00Z"
        retry,re=engine.transition(leased,w,MID,"RETRY_WAIT","operator",1,occurred_at=END,claim_id=token,expire=True,lease_expires_at=retry_at,evidence_ref="lease expiry")
        self.assertEqual(engine.validate(retry,w,[event,re],leased,[event]),[])
        ready,_=engine.transition(retry,w,MID,"READY","operator",2,occurred_at=retry_at)
        again,new=engine.transition(ready,w,MID,"LEASED","ai-worker",3,occurred_at=retry_at,lease_expires_at="2026-12-19T02:00:00Z")
        self.assertNotEqual(token,new["claim_id"])
        with self.assertRaisesRegex(ValueError,"stale or missing"):
            engine.transition(again,w,MID,"ACKNOWLEDGED","ai-worker",4,occurred_at=retry_at,claim_id=token,evidence_ref="old")

    def test_overlapping_paths_and_manual_lease_rewrite(self):
        w,q=fixture(); other=copy.deepcopy(q["messages"][0])
        other.update(message_id="ATMSG-TEST-0002",idempotency_key="test-key-0002")
        q["messages"].append(other)
        leased,event=claim(q,w)
        with self.assertRaisesRegex(ValueError,"overlapping"):
            engine.transition(leased,w,other["message_id"],"LEASED","ai-worker",1,occurred_at=NOW,lease_expires_at=END)
        tampered=copy.deepcopy(leased); tampered["revision"]+=1
        tampered["messages"][0]["lease"]["claim_id"]="f"*32
        self.assertTrue(any("cannot be rewritten" in x for x in engine.validate(tampered,w,[event],leased,[event])))

class GitAtomicClaimTests(unittest.TestCase):
    def test_two_independent_clones_one_remote_winner(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp); seed=root/"seed"; seed.mkdir()
            tx.git(seed,"init","-b","main")
            tx.git(seed,"config","user.name","Test"); tx.git(seed,"config","user.email","test@example.invalid")
            w,q=fixture(); d=seed/"ops/message-routing"; d.mkdir(parents=True)
            (d/"queue.json").write_text(json.dumps(q))
            (d/"workers.json").write_text(json.dumps(w))
            (d/"events.jsonl").write_text("")
            (d/"BOARD.md").write_text(engine.render(q,[]))
            tx.git(seed,"add","."); tx.git(seed,"commit","-m","fixture")
            base=tx.git(seed,"rev-parse","HEAD")
            remote=root/"remote.git"; tx.git(root,"clone","--bare",str(seed),str(remote))
            candidates=[]
            for name in ("one","two"):
                repo=root/name; tx.git(root,"clone",str(remote),str(repo))
                tx.git(repo,"config","user.name","Test"); tx.git(repo,"config","user.email","test@example.invalid")
                commit,event=tx.prepare(repo,base,MID,"LEASED","ai-worker",occurred_at=NOW,lease_expires_at=END)
                candidates.append((repo,commit,event))
            self.assertNotEqual(candidates[0][2]["claim_id"],candidates[1][2]["claim_id"])
            def attempt(candidate):
                try: return tx.publish(candidate[0],base,candidate[1])
                except tx.ClaimConflict: return None
            with ThreadPoolExecutor(max_workers=2) as pool:
                results=list(pool.map(attempt,candidates))
            self.assertEqual(sum(x is not None for x in results),1)
            winner=next(c for c in candidates if c[1] in results)
            self.assertEqual(tx.remote_head(winner[0]),winner[1])
            final=root/"final"; tx.git(root,"clone",str(remote),str(final))
            fd=final/"ops/message-routing"
            actual=json.loads((fd/"queue.json").read_text()); events=engine.read_events(fd/"events.jsonl")
            self.assertEqual(actual["revision"],1)
            self.assertEqual(len(events),1)
            self.assertEqual(actual["messages"][0]["lease"]["claim_id"],winner[2]["claim_id"])
            self.assertEqual((fd/"BOARD.md").read_text(),engine.render(actual,events))
            self.assertEqual(engine.validate(actual,w,events,q,[]),[])
            with self.assertRaises(tx.ClaimConflict):
                tx.publish(winner[0],base,next(c[1] for c in candidates if c!=winner))

if __name__=="__main__": unittest.main()
