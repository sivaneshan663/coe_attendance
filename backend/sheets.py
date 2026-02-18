import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import pandas as pd

# ---------- GOOGLE SHEETS AUTH ----------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "config/credentials.json", scope
)
client = gspread.authorize(creds)


# ---------- HELPERS ----------
def get_sheet(sheet_id):
    return client.open_by_key(sheet_id).sheet1


# ---------- VIEW ATTENDANCE ----------
def get_attendance(sheet_id):
    sheet = get_sheet(sheet_id)
    return sheet.get_all_records()


# ---------- MARK ATTENDANCE (BY STUDENT_ID) ----------
def mark_attendance(sheet_id, student_id, status):
    sheet = get_sheet(sheet_id)
    records = sheet.get_all_records()

    today = datetime.now().strftime("%Y-%m-%d")

    headers = sheet.row_values(1)
    if today not in headers:
        headers.append(today)
        sheet.update_cell(1, len(headers), today)

    col = headers.index(today) + 1

    for i, row in enumerate(records, start=2):
        if str(row["student_id"]) == str(student_id):
            sheet.update_cell(i, col, status)
            return True, row["name"]

    return False, None


# ---------- MARK ATTENDANCE (BY ROLL NO) ----------
def mark_attendance_by_roll(sheet_id, roll_no, status="P"):
    sheet = get_sheet(sheet_id)
    records = sheet.get_all_records()

    today = datetime.now().strftime("%Y-%m-%d")

    headers = sheet.row_values(1)
    if today not in headers:
        headers.append(today)
        sheet.update_cell(1, len(headers), today)

    col = headers.index(today) + 1

    for i, row in enumerate(records, start=2):
        if str(row["roll_no"]) == str(roll_no):
            sheet.update_cell(i, col, status)
            return True, row["name"]

    return False, None


# ---------- CHECK STUDENT ID ----------
def student_id_exists(sheet_id, student_id):
    records = get_attendance(sheet_id)
    return any(str(r["student_id"]) == str(student_id) for r in records)


# ---------- ADD NEW STUDENT ----------
def add_new_student(sheet_id, student_id, roll_no, name):
    sheet = get_sheet(sheet_id)
    sheet.append_row([student_id, roll_no, name])


# ---------- DOWNLOAD EXCEL ----------
def download_as_excel(sheet_id):
    data = get_attendance(sheet_id)
    return pd.DataFrame(data)
