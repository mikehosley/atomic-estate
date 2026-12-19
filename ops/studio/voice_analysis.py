"""Deterministic acoustic measurements for PCM16 mono, not semantic inference."""
import math,struct,wave,io
def measure(wav):
    with wave.open(io.BytesIO(wav),"rb") as w:
        if w.getsampwidth()!=2 or w.getnchannels()!=1: raise ValueError("PCM16 mono required")
        rate=w.getframerate()
        samples=[x[0] for x in struct.iter_unpack("<h",w.readframes(w.getnframes()))]
    n=len(samples)
    return {"frames":n,"duration_seconds":n/rate,"peak":max(map(abs,samples),default=0),"rms":math.sqrt(sum(x*x for x in samples)/n) if n else 0}
