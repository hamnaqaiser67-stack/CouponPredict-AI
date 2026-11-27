
import bcrypt
import sqlite3

def hash_password(password):

    hashed = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    return hashed.decode()


def signup(name, email, password):

    hashed_password = hash_password(password)

    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()

    try:

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()

def login(email, password):

    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT name, password FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        if bcrypt.checkpw(
            password.encode(),
            user[1].encode()
        ):
            return user[0]

    return None

import bcrypt
import sqlite3

def hash_password(password):

    hashed = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    return hashed.decode()


def signup(name, email, password):

    hashed_password = hash_password(password)

    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()

    try:

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()




