"""YouTube upload adapter. Credentials supplied externally, never committed."""
from pathlib import Path

def upload(service, media, *, channel_id, title, approved_private_upload):
    if approved_private_upload is not True or not channel_id or not title.strip():
        raise ValueError("approved private upload and channel identity required")
    channels=service.channels().list(part="id",mine=True).execute().get("items",[])
    if {c["id"] for c in channels}!={channel_id}:
        raise PermissionError("authenticated channel does not match configured channel")
    source=Path(media).resolve(strict=True)
    if not source.is_file(): raise ValueError("media file required")
    from googleapiclient.http import MediaFileUpload
    request=service.videos().insert(part="snippet,status",
        body={"snippet":{"title":title},"status":{"privacyStatus":"private"}},
        media_body=MediaFileUpload(str(source),resumable=True))
    response=request.execute()
    if not response.get("id"): raise RuntimeError("upload receipt missing")
    verified=service.videos().list(part="snippet,status",id=response["id"]).execute().get("items",[])
    if len(verified)!=1 or verified[0]["snippet"]["channelId"]!=channel_id or verified[0]["status"]["privacyStatus"]!="private":
        raise RuntimeError("upload verification failed; reconcile receipt before retry: "+response["id"])
    return {"youtube_id":response["id"],"channel_id":channel_id,"privacy":"private"}
