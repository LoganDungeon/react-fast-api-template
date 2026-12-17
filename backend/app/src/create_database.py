import sqlite3

DB_PATH = "./data_init/dummy.db.local"
USERS_FILE_PATH = "./data_init/users.txt"


def main():
    """creates the database needed by the app"""

    # connect to the database or create it if it doesnt exist
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # create dummy table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dummy (
            dummy_id INTEGER PRIMARY KEY,
            dummy_data TEXT
        )
    """)

    cursor.execute(
        "INSERT OR IGNORE INTO dummy (dummy_id, dummy_data) VALUES (?, ?)",
        (0, "foo"),
    )

    cursor.execute(
        "INSERT OR IGNORE INTO dummy (dummy_id, dummy_data) VALUES (?, ?)",
        (1, "bar"),
    )

    conn.commit()

    # create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            token TEXT PRIMARY KEY,
            username TEXT
        )
    """)

    # add users to database
    with open(USERS_FILE_PATH, "r", encoding="UTF-8") as f:
        for line in f:
            username, token = line.strip().split(";")
            cursor.execute(
                "INSERT INTO users (token, username) VALUES (?, ?)",
                (token, username),
            )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    main()
