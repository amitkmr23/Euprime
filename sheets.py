import os
import gspread
from google.oauth2.service_account import Credentials


def upload(df, sheet_name, share_email=None):
    """Create or open a Google Sheet and upload `df`. Returns the sheet URL.

    Behavior:
    - If environment variable `GOOGLE_SHEET_ID` is set, open that sheet and overwrite sheet1.
    - Otherwise, create a new sheet with `sheet_name` in the service account's Drive.
    - If `share_email` is provided, attempt to share the sheet with that email.

    Raises FileNotFoundError when service account JSON is not found.
    """

    # Locate service account JSON (env var > module dir > CWD)
    service_file = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if not service_file or not os.path.exists(service_file):
        module_path = os.path.join(os.path.dirname(__file__), "service_account.json")
        if os.path.exists(module_path):
            service_file = module_path
        elif os.path.exists("service_account.json"):
            service_file = "service_account.json"

    if not service_file or not os.path.exists(service_file):
        raise FileNotFoundError(
            "'service_account.json' not found. Create a Google service account JSON and place it at the project root, or set the path via environment variable 'GOOGLE_APPLICATION_CREDENTIALS'."
        )

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]
    creds = Credentials.from_service_account_file(service_file, scopes=scopes)
    client = gspread.authorize(creds)

    sheet_id = os.getenv("GOOGLE_SHEET_ID")
    if sheet_id:
        sh = client.open_by_key(sheet_id)
    else:
        sh = client.create(sheet_name)

    ws = sh.sheet1
    try:
        ws.clear()
    except Exception:
        # Ignore clear errors (e.g., insufficient permissions)
        pass

    ws.update([df.columns.tolist()] + df.values.tolist())

    if share_email:
        try:
            sh.share(share_email, perm_type="user", role="writer")
        except Exception:
            # Sharing can fail if API/permissions not present — ignore
            pass

    return sh.url
