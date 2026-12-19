"""Synthetic/local PCM transport; no external provider or publication."""
import hashlib
import base64
import wave
import io

LAYERS = ("identity transport acoustic prosody semantic instructional editorial localization provider commercial governance operational intelligence").split()

def packetize(wav, session_id, frames=960):
    if not isinstance(session_id,str) or not session_id or not 1 <= frames <= 48000:
        raise ValueError("invalid session or frame count")
    with wave.open(io.BytesIO(wav), "rb") as src:
        rate, width, channels = src.getframerate(), src.getsampwidth(), src.getnchannels()
        chunks = []
        offset = 0
        while True:
            data = src.readframes(frames)
            if not data: break
            chunks.append({"sequence":len(chunks),"frame_offset":offset,"sha256":hashlib.sha256(data).hexdigest(),"pcm":base64.b64encode(data).decode("ascii")})
            offset += len(data)//(width*channels)
    layers = {k:{"status":"pending"} for k in LAYERS}
    layers["identity"] = {"status":"local_reference","session_id":session_id}
    layers["acoustic"] = {"status":"measured","rate":rate,"width":width,"channels":channels,"frames":offset}
    layers["transport"] = {"status":"packetized","chunks":len(chunks)}
    return {"version":1,"layers":layers,"chunks":chunks}

def reconstruct(packet):
    a = packet["layers"]["acoustic"]
    offset = 0
    out = io.BytesIO()
    with wave.open(out,"wb") as dst:
        dst.setparams((a["channels"],a["width"],a["rate"],0,"NONE","not compressed"))
        for i,c in enumerate(packet["chunks"]):
            data = base64.b64decode(c["pcm"],validate=True)
            stride = a["width"]*a["channels"]
            if c["sequence"] != i or c["frame_offset"] != offset or not data or len(data)%stride or hashlib.sha256(data).hexdigest()!=c["sha256"]:
                raise ValueError("packet integrity failure")
            dst.writeframesraw(data)
            offset += len(data)//stride
        if offset != a["frames"] or len(packet["chunks"]) != packet["layers"]["transport"]["chunks"]:
            raise ValueError("incomplete stream")
    return out.getvalue()
