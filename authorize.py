#!/usr/bin/env python3
"""Authorize this machine to upload to YOUR YouTube channel (one-time).

Usage:
  python3 authorize.py /path/to/client_secret.json

Steps:
1. Paste the authorization URL that appears in the terminal.
2. Open it in YOUR browser, sign in to the Google account that owns
   the channel you want to upload to, and click Allow.
3. Your browser will fail to load localhost:8080 — that is expected.
   Copy the "code=..." value from the address bar and paste it here.

Tokens are saved to ~/.config/yt_upload/token.json (never in the repo).
"""
import json, os, sys
from google_auth_oauthlib.flow import Flow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
TOKEN_PATH = os.path.expanduser("~/.config/yt_upload/token.json")
REDIRECT_URI = "http://localhost:8080/"

if len(sys.argv) < 2:
    sys.exit("Usage: python3 authorize.py /path/to/client_secret.json")

flow = Flow.from_client_secrets_file(sys.argv[1], scopes=SCOPES, redirect_uri=REDIRECT_URI)
auth_url, _ = flow.authorization_url(access_type="offline", prompt="consent")
print("\n1. Buka pautan ini dalam pelayar anda:\n\n" + auth_url + "\n")
print("2. Log masuk ke akaun Google yang milik saluran YouTube anda, lalu Allow.\n")
print("3. Peralih akan 'tahad' ke localhost:8080 — normal. Salin nilai code= dari alamat\n   dan taipkan di bawah.\n")
code = input("Masukkan code: ").strip()
flow.fetch_token(code=code)
creds = flow.credentials
os.makedirs(os.path.dirname(TOKEN_PATH), exist_ok=True)
with open(TOKEN_PATH, "w") as f:
    f.write(creds.to_json())
print(f"\nOK. Token disimpan di {TOKEN_PATH} (auto-refresh, tidak perlu login lagi).")