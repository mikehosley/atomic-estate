#!/usr/bin/env python3
"""Collect package/CUDA evidence; never starts training."""
import argparse, importlib.metadata as md, json, platform, subprocess, sys
from pathlib import Path

def run(args):
    try:
        p=subprocess.run(args,text=True,capture_output=True,timeout=90)
        return {"returncode":p.returncode,"stdout":p.stdout[-12000:],"stderr":p.stderr[-4000:]}
    except Exception as e: return {"returncode":None,"error":repr(e)}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--output",required=True,type=Path); a=ap.parse_args()
    packages={}
    for name in ("torch","torchaudio","numpy","transformers","GPT-SoVITS"):
        try:
            d=md.distribution(name); packages[name]={"installed":True,"canonical_name":d.metadata.get("Name"),"version":d.version}
        except md.PackageNotFoundError: packages[name]={"installed":False}
    evidence={"python":sys.version,"platform":platform.platform(),"packages":packages,
      "pip_check":run([sys.executable,"-m","pip","check"]),
      "pip_freeze":run([sys.executable,"-m","pip","freeze"]),
      "cuda":{"available":False,"smoke_tests":[],"training_ready":False}}
    try:
        import torch
        c=evidence["cuda"]; c.update({"available":bool(torch.cuda.is_available()),"torch_version":torch.__version__,"cuda_build":torch.version.cuda})
        if c["available"]:
            c["device_name"]=torch.cuda.get_device_name(0); c["device_properties"]=str(torch.cuda.get_device_properties(0))
            for batch in (1,2,4):
                item={"batch_size":batch,"passed":False}
                try:
                    torch.cuda.empty_cache()
                    x=torch.randn((batch,1024,1024),device="cuda"); y=torch.randn((batch,1024,1024),device="cuda")
                    z=torch.bmm(x,y); torch.cuda.synchronize()
                    item.update({"passed":bool(torch.isfinite(z).all().item()),"allocated_bytes":int(torch.cuda.memory_allocated())})
                    del x,y,z
                except Exception as e: item["error"]=repr(e)
                c["smoke_tests"].append(item)
                if not item["passed"]: break
            c["training_ready"]=bool(c["smoke_tests"] and c["smoke_tests"][0]["passed"])
    except Exception as e: evidence["cuda"]["error"]=repr(e)
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(evidence,indent=2)+"\n")
    print(json.dumps({"output":str(a.output),"cuda_available":evidence["cuda"].get("available"),"training_ready":evidence["cuda"].get("training_ready",False)}))
    return 0 if evidence["pip_check"]["returncode"]==0 else 2
if __name__=="__main__": sys.exit(main())
