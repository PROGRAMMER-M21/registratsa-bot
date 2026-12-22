import sqlite3


DB_NAME="users.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    with connect() as con:
        con.execute(
            "\n"
            "        CREATE TABLE IF NOT EXISTS users\n"
            "        (\n"
            "            tg_id INTEGER PRIMERY KEY,\n"
            "            full_name TEXT,\n"
            "            phone TEXT,\n"
            "            lat REAL,\n"
            "            lon REAL\n"
            "        )\n"
            "        "
        )

def add_users(tg_id, full_name, phone,lat,lon):
    with connect() as con:
        con.execute(
            """
            INSERT OR REPLACE INTO users (tg_id, full_name,phone,lat, lon)
            VALUES(?,?,?,?,?)
        """,(tg_id,full_name,phone,lat,lon),)


def get_user(tg_id):
    with connect() as con:
        cur = con.cursor()
        cur.execute("""
        SELECT * FROM users WHERE tg_id =?
        """,(tg_id,),)
        return cur.fetchone()

