import json
import os
import gspread
from oauth2client.service_account import ServiceAccountCredentials

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]


def _get_credentials():
    json_blob = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")
    if json_blob:
        return ServiceAccountCredentials.from_json_keyfile_dict(
            json.loads(json_blob),
            scope
        )

    credential_path = (
        os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
        or os.getenv("SHEET_AGENT_JSON_PATH")
        or "sheet-agent.json"
    )

    if not os.path.exists(credential_path):
        raise FileNotFoundError(
            "Google service account credentials not found. Set GOOGLE_SERVICE_ACCOUNT_JSON or provide a credentials file path."
        )

    return ServiceAccountCredentials.from_json_keyfile_name(
        credential_path,
        scope
    )


def save_to_sheet(products):

    creds = _get_credentials()

    client = gspread.authorize(creds)

    sheet = client.open(
        "AI Product Research Results"
    ).sheet1

    for product in products:

        sheet.append_row([
            product["title"],
            product["category"],
            product["price"],
            product["rating"]
        ])