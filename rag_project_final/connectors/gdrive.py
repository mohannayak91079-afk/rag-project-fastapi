
from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
import io, os, json
from googleapiclient.http import MediaIoBaseDownload

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
STATE_FILE = "data/sync_state.json"

def get_drive_service():
    creds = Credentials.from_service_account_file('service_account.json', scopes=SCOPES)
    return build('drive', 'v3', credentials=creds)

def load_state():
    if not os.path.exists(STATE_FILE):
        return {}
    with open(STATE_FILE, "r") as f:
        return json.load(f)

def save_state(state):
    os.makedirs("data", exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def fetch_files():
    service = get_drive_service()
    results = service.files().list(
        pageSize=50,
        fields="files(id, name, mimeType, modifiedTime)"
    ).execute()
    return results.get('files', [])

def download_file(file):
    service = get_drive_service()
    file_id = file["id"]
    name = file["name"]
    mime = file["mimeType"]

    path = f"data/{name}"

    if mime == "application/vnd.google-apps.document":
        request = service.files().export_media(fileId=file_id, mimeType='text/plain')
    else:
        request = service.files().get_media(fileId=file_id)

    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        _, done = downloader.next_chunk()

    with open(path, "wb") as f:
        f.write(fh.getvalue())

    return path
