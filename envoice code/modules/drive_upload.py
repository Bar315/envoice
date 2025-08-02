# File: modules/drive_upload.py
import logging
import time
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

def upload_to_drive(file_path: str, creds_path: str) -> str | None:
    """
    Uploads a file to Google Drive and returns a shareable link.

    Args:
        file_path: The path to the file to upload.
        creds_path: The path to the Google service account credentials.

    Returns:
        A shareable link to the uploaded file, or None if an error occurs.
    """
    try:
        creds = service_account.Credentials.from_service_account_file(
            creds_path, scopes=['https://www.googleapis.com/auth/drive']
        )
        service = build('drive', 'v3', credentials=creds)

        file_metadata = {'name': file_path.split('/')[-1]}
        media = MediaFileUpload(file_path, mimetype='application/pdf')

        for attempt in range(3):
            try:
                file = service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields='id, webViewLink'
                ).execute()
                
                # Make the file publicly readable
                service.permissions().create(
                    file_id=file.get('id'),
                    body={'type': 'anyone', 'role': 'reader'}
                ).execute()

                return file.get('webViewLink')

            except Exception as e:
                logging.error(f"Google Drive API error on attempt {attempt + 1}: {e}")
                time.sleep(2)

    except Exception as e:
        logging.error(f"Failed to authenticate with Google Drive: {e}")

    return None
