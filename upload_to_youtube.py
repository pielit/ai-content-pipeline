#!/usr/bin/env python3
"""Upload a video file to YOUR YouTube channel.

Usage:
  python3 upload_to_youtube.py <video.mp4> <title> <description> [--privacy public|unlisted|private]

Requires ~/.config/yt_upload/token.json (see authorize.py).
Title/description: plain text. For a Shorts, keep it vertical (<=3 min) and
the first line of the title should hook; hashtags go in the description.
"""
import os, sys
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

TOKEN_PATH = os.path.expanduser("~/.config/yt_upload/token.json")

def get_service():
    if not os.path.exists(TOKEN_PATH):
        sys.exit("No token yet. Run: python3 authorize.py /path/to/client_secret.json")
    creds = Credentials.from_authorized_user_file(TOKEN_PATH)
    if not creds.valid:
        creds.refresh(Request())
        with open(TOKEN_PATH, "w") as f:
            f.write(creds.to_json())
    return build("youtube", "v3", credentials=creds)

if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit("Usage: python3 upload_to_youtube.py <video.mp4> <title> <description> [--privacy public|unlisted|private]")
    video, title, description = sys.argv[1], sys.argv[2], sys.argv[3]
    privacy = "public"
    if "--privacy" in sys.argv:
        privacy = sys.argv[sys.argv.index("--privacy") + 1]
    if not os.path.exists(video):
        sys.exit(f"Video not found: {video}")

    youtube = get_service()
    body = {
        "snippet": {"title": title, "description": description, "tags": ["ai percuma", "tutorial"]},
        "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False},
    }
    media = MediaFileUpload(video, chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/mp4")
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Upload: {int(status.progress() * 100)}%")
    print(f"\nUPLOADED: https://youtu.be/{response['id']}  (id: {response['id']})")
    print("Note: newly created videos need your channel verified/public setting to become public;")
    print("check YouTube Studio if it does not appear immediately.")