'''import serial
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import time

# -------- CONFIG --------
PORT = "/dev/ttyUSB0"
BAUD = 19200              # 🔥 MUST MATCH ESP32
SHEET_NAME = "Sample_att"
# ------------------------

# Google Sheets authentication
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "config/credentials.json", scope
)
client = gspread.authorize(creds)
sheet = client.open(SHEET_NAME).sheet1

# -------- SERIAL SETUP --------
ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)  # allow ESP32 reset

# 🔥 SEND 'A' TO ENTER ATTENDANCE MODE
ser.write(b'A\n')
print("Sent 'A' to ESP32 → Attendance mode activated")

print("Attendance updater running... Waiting for fingerprint...")

# -------- MAIN LOOP --------
while True:
    raw = ser.readline()

    if not raw:
        continue

    # Decode safely
    data = raw.decode(errors="ignore").strip()

    # Ignore NULLs & empty
    if not data or data == "\x00":
        continue

    # Debug print
    print("RAW SERIAL DATA:", repr(data))

    # -------- PARSE FINGERPRINT ID --------
    if not data.startswith("ID:"):
        continue

    sid = data.split(":")[1].strip()
    print("Fingerprint detected! ID =", sid)

    # -------- UPDATE GOOGLE SHEET --------
    records = sheet.get_all_records()
    found = False

    for i, row in enumerate(records, start=2):
        if str(row["student_id"]) == sid:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            sheet.update_cell(i, 3, "P")        # Status
            sheet.update_cell(i, 4, timestamp)  # Timestamp

            print(f"✅ Attendance marked for {row['Name']}")
            found = True
            break

    if not found:
        print("❌ Student ID not found in sheet")

    time.sleep(1)  # prevent duplicate fast reads'''
'''import serial
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import time

# ---------------- CONFIG ----------------
PORT = "/dev/ttyUSB0"        # Linux: /dev/ttyUSB0 or /dev/ttyACM0
BAUD = 19200                # MUST match ESP32 Serial.begin()
SHEET_NAME = "Sample_att"    # Google Sheet name
CREDENTIALS_FILE = "config/credentials.json"
# ----------------------------------------

print("🔄 Starting Attendance System...")

# ---------- GOOGLE SHEETS AUTH ----------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    CREDENTIALS_FILE, scope
)
client = gspread.authorize(creds)
sheet = client.open(SHEET_NAME).sheet1

print("✅ Connected to Google Sheet")

# ---------- SERIAL SETUP ----------
ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)  # allow ESP32 reset

# ---------- ENTER ATTENDANCE MODE ----------
ser.write(b'A\n')
print("📤 Sent 'A' → ESP32 Attendance Mode ON")

print("👆 Waiting for fingerprint scans...\n")

# ---------- MAIN LOOP ----------
while True:
    raw = ser.readline()

    if not raw:
        continue

    data = raw.decode(errors="ignore").strip()

    # Ignore garbage / empty
    if not data or data == "\x00":
        continue

    print("📥 SERIAL:", repr(data))

    # Expecting: ID:<number>
    if not data.startswith("ID:"):
        continue

    sid = data.split(":")[1].strip()
    print(f"🆔 Fingerprint detected → ID {sid}")

    # ---------- DATE COLUMN HANDLING ----------
    today = datetime.now().strftime("%Y-%m-%d")
    header = sheet.row_values(1)

    if today not in header:
        sheet.update_cell(1, len(header) + 1, today)
        header.append(today)
        print(f"📅 Created new column for {today}")

    date_col = header.index(today) + 1

    # ---------- FIND STUDENT ----------
    records = sheet.get_all_records()
    found = False

    for row_index, row in enumerate(records, start=2):
        if str(row["student_id"]) == sid:
            sheet.update_cell(row_index, date_col, "P")
            print(f"✅ Attendance marked for {row['Name']}")
            found = True
            break

    if not found:
        print("❌ Student ID NOT found in sheet")

    # Prevent duplicate scans
    time.sleep(2)'''

import serial
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import time

# ---------------- CONFIG ----------------
PORT = "/dev/ttyUSB0"              # Linux: /dev/ttyUSB0 or /dev/ttyACM0
BAUD = 19200                      # MUST match ESP32 Serial.begin()
SHEET_NAME = "Sample_att"
CREDENTIALS_FILE = "config/credentials.json"
# ----------------------------------------

print("🔄 Starting Attendance System...")

# ---------- GOOGLE SHEETS AUTH ----------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    CREDENTIALS_FILE, scope
)
client = gspread.authorize(creds)
sheet = client.open(SHEET_NAME).sheet1

print("✅ Connected to Google Sheet")

# ---------- SERIAL SETUP ----------
ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)  # allow ESP32 reset

# ---------- ENTER ATTENDANCE MODE ----------
ser.write(b'A')   # IMPORTANT: no newline
print("📤 Sent 'A' → ESP32 Attendance Mode ON")

print("👆 Waiting for fingerprint scans...\n")

# ---------- MAIN LOOP ----------
while True:
    raw = ser.readline()

    if not raw:
        continue

    data = raw.decode(errors="ignore").strip()

    # Ignore garbage / empty
    if not data or data == "\x00":
        continue

    print("📥 SERIAL:", repr(data))

    # Expecting: ID:<number>
    if not data.startswith("ID:"):
        continue

    sid = data.split(":")[1].strip()
    print(f"🆔 Fingerprint detected → ID {sid}")

    # ---------- DATE COLUMN HANDLING ----------
    today = datetime.now().strftime("%Y-%m-%d")
    header = sheet.row_values(1)

    if today not in header:
        sheet.update_cell(1, len(header) + 1, today)
        header.append(today)
        print(f"📅 Created new column for {today}")

    date_col = header.index(today) + 1

    # ---------- FIND STUDENT ----------
    records = sheet.get_all_records()
    found = False

    for row_index, row in enumerate(records, start=2):
        if str(row["student_id"]) == sid:
            time_str = datetime.now().strftime("%I:%M:%S %p")
            sheet.update_cell(
                row_index,
                date_col,
                f"P ({time_str})"
            )
            print(f"✅ Attendance marked for {row['Name']} at {time_str}")
            found = True
            break

    if not found:
        print("❌ Student ID NOT found in sheet")

    # Prevent duplicate scans
    time.sleep(2)
