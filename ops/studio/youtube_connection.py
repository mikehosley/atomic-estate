"""Use externally provisioned OAuth credentials; never log credential material."""
import os

def connect():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    names=("YOUTUBE_CLIENT_ID","YOUTUBE_CLIENT_SECRET","YOUTUBE_REFRESH_TOKEN","YOUTUBE_CHANNEL_ID")
    missing=[name for name in names if not os.environ.get(name)]
    if missing:
        return None,{"status":"blocked","missing_configuration":missing}
    credentials=Credentials(None,refresh_token=os.environ[names[2]],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ[names[0]],client_secret=os.environ[names[1]])
    credentials.refresh(Request())
    service=build("youtube","v3",credentials=credentials,cache_discovery=False)
    channels=service.channels().list(part="id,snippet",mine=True).execute().get("items",[])
    expected=os.environ[names[3]]
    if {c["id"] for c in channels}!={expected}:
        return None,{"status":"blocked","reason":"channel identity mismatch"}
    return service,{"status":"read_verified","channel_id":expected,
                    "channel_title":channels[0]["snippet"]["title"],
                    "upload_verified":False}

if __name__=="__main__":
    import json
    _,report=connect()
    print(json.dumps(report))
    raise SystemExit(0 if report["status"]=="read_verified" else 2)
