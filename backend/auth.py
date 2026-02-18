from werkzeug.security import generate_password_hash, check_password_hash
from db import get_db

def signup_user(data):
    db = get_db()
    cur = db.cursor(dictionary=True)

    try:
        cur.execute(
            """
            INSERT INTO coe_users (name, email, username, password_hash, sheet_id)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                data["name"],
                data["email"],
                data["username"],
                generate_password_hash(data["password"]),
                data["sheet_id"]   # 🔥 REQUIRED
            )
        )
        db.commit()

    except Exception as e:
        print("Signup DB error:", e)
        raise e   # 🔥 IMPORTANT: propagate real error

    finally:
        cur.close()
        db.close()


def login_user(username, password):
    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute(
        """
        SELECT id, name, username, password_hash, sheet_id
        FROM coe_users
        WHERE username = %s
        """,
        (username,)
    )

    user = cur.fetchone()

    cur.close()
    db.close()

    if user and check_password_hash(user["password_hash"], password):
        return user

    return None
