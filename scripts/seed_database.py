
import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_FILE = BASE_DIR / "flask_demo.db"
DATA_FILE = BASE_DIR / "data" / "generated_sites.json"


def seed_database():
    with open(DATA_FILE, "r") as file:
        sites = json.load(file)
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    try:
        cursor.executemany(
            """
            INSERT INTO sites (rayze_id, site, country, status)
            VALUES (?, ?, ?, ?)
            """,
            [
                (
                    site["rayze_id"],
                    site["site"],
                    site["country"],
                    site["status"]
                )
                for site in sites
            ]
        )

        connection.commit()
        print(f"Successfully inserted {len(sites)} records.")

    except sqlite3.IntegrityError as error:
        connection.rollback()
        print(f"Database integrity error: {error}")

    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()
