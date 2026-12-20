import os
import sqlite3

def get_con():
    try:
        con = sqlite3.connect(os.path.join(os.path.dirname(os.path.abspath(__file__)), "code.db"))
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        print("Подключено")
        return con
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    get_con()
