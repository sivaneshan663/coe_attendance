from flask import Flask, request, jsonify, session, send_file
from flask_cors import CORS
from auth import signup_user, login_user
from sheets import get_attendance, mark_attendance, download_as_excel, mark_attendance_by_roll, student_id_exists, add_new_student
from datetime import timedelta
import io

app = Flask(__name__)
app.secret_key = "change_this_later"
app.permanent_session_lifetime = timedelta(hours=4)

# ✅ CORS CONFIG (FIXED)
CORS(
    app,
    supports_credentials=True,
    origins=["http://localhost:5173"],
    allow_headers=["Content-Type"],
    methods=["GET", "POST", "OPTIONS"]
)

# ✅ HANDLE PREFLIGHT REQUESTS
@app.before_request
def handle_preflight():
    if request.method == "OPTIONS":
        return jsonify({}), 200

# ---------------- TEST ----------------
@app.route("/test")
def test():
    return "Backend running"

# ---------- SIGNUP ----------
@app.route("/signup", methods=["POST"])
def signup():
    try:
        signup_user(request.json)
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 400

# ---------- LOGIN ----------
@app.route("/login", methods=["POST"])
def login():
    user = login_user(
        request.json["username"],
        request.json["password"]
    )

    if user:
        session["user_id"] = user["id"]
        session["sheet_id"] = user["sheet_id"]
        session.permanent = True

        return jsonify({"success": True, "name": user["name"]})

    return jsonify({"success": False}), 401

# ---------- LOGOUT ----------
@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"success": True})

# ---------- VIEW ATTENDANCE ----------
@app.route("/attendance", methods=["GET"])
def attendance():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify(
        get_attendance(session["sheet_id"])
    )

# ---------- MARK ATTENDANCE ----------
@app.route("/mark", methods=["POST"])
def mark():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    ok, name = mark_attendance(
        session["sheet_id"],
        request.json["student_id"],
        request.json["status"]
    )

    if ok:
        return jsonify({"success": True, "message": f"{name} marked"})
    return jsonify({"success": False, "message": "Student not found"}), 404

# ---------- DOWNLOAD ----------
@app.route("/download", methods=["GET"])
def download():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    df = download_as_excel(session["sheet_id"])
    buffer = io.BytesIO()
    df.to_excel(buffer, index=False)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="attendance.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

if __name__ == "__main__":
    app.run(debug=True)
