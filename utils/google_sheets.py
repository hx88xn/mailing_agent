import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

creds = Credentials.from_service_account_file("secret.json", scopes=SCOPES)
client = gspread.authorize(creds)
sheets=client.open("Clients")

def get_sheets():
    return sheets