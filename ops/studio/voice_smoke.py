"""Exercise the local voice pipeline without private recordings."""
import io,wave,json
from voice_packet import packetize,reconstruct
from voice_analysis import measure
from voice_reassembly import assemble
def smoke():
    buf=io.BytesIO()
    with wave.open(buf,"wb") as w:
        w.setparams((1,2,48000,0,"NONE","not compressed"))
        w.writeframes(b"\x00\x01"*4800)
    source=buf.getvalue()
    p=packetize(source,"synthetic-smoke")
    if reconstruct(p)!=source: raise ValueError("roundtrip mismatch")
    result=measure(assemble(p,[(0,960),(1920,2880)]))
    if result["frames"]!=1920: raise ValueError("assembly mismatch")
    return {"synthetic":True,"roundtrip":True,"assembly":result}
if __name__=="__main__": print(json.dumps(smoke()))
