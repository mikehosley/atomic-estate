"""Reassemble frame ranges from an integrity-checked PCM packet."""
import io,wave
from voice_packet import reconstruct
def assemble(packet,ranges):
    source=reconstruct(packet)
    out=io.BytesIO()
    with wave.open(io.BytesIO(source),"rb") as src,wave.open(out,"wb") as dst:
        dst.setparams(src.getparams())
        total=src.getnframes()
        for start,end in ranges:
            if type(start) is not int or type(end) is not int or not 0<=start<end<=total: raise ValueError("invalid range")
            src.setpos(start)
            dst.writeframesraw(src.readframes(end-start))
    return out.getvalue()
