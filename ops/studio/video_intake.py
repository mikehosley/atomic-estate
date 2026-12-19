"""Local media intake; never uploads or modifies the original."""
import hashlib
import json
import subprocess
from pathlib import Path

def inspect(source):
    source=Path(source).resolve(strict=True)
    if not source.is_file(): raise ValueError("file required")
    digest=hashlib.sha256()
    with source.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            digest.update(chunk)
    result=subprocess.run(["ffprobe","-v","error","-show_streams","-show_format",
        "-of","json",str(source)],capture_output=True,text=True,check=True,timeout=60)
    metadata=json.loads(result.stdout)
    if not any(s.get("codec_type")=="video" for s in metadata["streams"]):
        raise ValueError("video stream required")
    return {"sha256":digest.hexdigest(),"bytes":source.stat().st_size,
            "metadata":metadata,"release_authorized":False}

def extract_audio(source,destination):
    source=Path(source).resolve(strict=True)
    destination=Path(destination).resolve()
    if destination==source or destination.exists() or destination.suffix.lower()!=".wav":
        raise ValueError("new WAV destination required")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-n","-i",str(source),
        "-map","0:a:0","-vn","-ac","1","-ar","16000","-c:a","pcm_s16le",
        str(destination)],check=True,timeout=300)
    return destination
