import sqlite3
try:
    from .db_con import get_con
except ImportError:
    from db_con import get_con


def user_select_all():
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM users
        WHERE id IN (SELECT MIN(id) FROM users GROUP BY fio)
        """)
        res = res.fetchall()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite users_select_all", error)


def login_psw_select(login):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute("SELECT psw, note FROM login_note WHERE login = ?", (login,))
        return res.fetchone()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def login_psw_select_one(login):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute(
            """
        SELECT * FROM login_note WHERE login = ?
        """,
            (login,),
        )
        res = res.fetchall()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite login_psw_select_one", error)

def users_select_all_ball(name):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT users.*, predmet.name, ball.results FROM users
        LEFT JOIN ball ON users.id = ball.id_user
        LEFT JOIN predmet ON ball.id_predmet = predmet.id
        WHERE users.id = (SELECT MIN(id) FROM users WHERE fio = ?)
        ORDER BY predmet.id, ball.id
        """, (name,))
        res = res.fetchall()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite users_select_all_ball", error)

def predmet_select_all():
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM predmet
        """)
        res = res.fetchall()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite predmet_select_all", error)

def type_select_all():
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM types
        """)
        res = res.fetchall()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite type_select_all", error)

def name_method_select(name):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM types_vault WHERE id_metods = (select id from types where name = ?)
        """, (name,))
        res = res.fetchall()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite name_method_select", error)

def info_name_method_select(name):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM types_vault WHERE metods = ?
        """, (name,))
        res = res.fetchall()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite name_method_select", error)
