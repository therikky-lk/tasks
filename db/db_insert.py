import sqlite3

try:
    from .db_con import get_con
except ImportError:
    from db_con import get_con

def user_insert(fio, age, phone, height):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        c.execute(
            """INSERT OR IGNORE INTO users (fio, age, phone, height) VALUES (?, ?, ?, ?)""",
            (fio, age, phone, height))
        con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)

def login_insert(login, psw, note, id_user):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        c.execute(
            """INSERT OR IGNORE INTO login_note (login, psw, note, id_user) VALUES (?, ?, ?, (select id from users where fio = ?))""",
            (login, psw, note, id_user))
        con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)

def types_insert(name):
    try:
        con = get_con()
        with con:
            c = con.cursor()
            c.execute("INSERT OR IGNORE INTO types (name) VALUES (?)", (name,))
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)

def typesvault_insert(id_metods, metods, des):
    try:
        con = get_con()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT OR IGNORE INTO types_vault (id_metods, metods, des)
                   VALUES ((SELECT id FROM types WHERE name = ?), ?, ?)""",
                (id_metods, metods, des)
            )
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)

def predmet_insert(name, con=None):
    if con == None:
        con = get_con()
        con.execute("INSERT INTO predmet (name) VALUES (?)", (name,))
        con.commit()
    else:
        con.execute("INSERT INTO predmet (name) VALUES (?)", (name,))

def ball_insert(id_user, results, id_predmet, con=None):
    sql = """INSERT INTO ball (id_user, results, id_predmet)
             VALUES (
                 (SELECT MIN(id) FROM users WHERE fio = ?),
                 ?,
                 (SELECT MIN(id) FROM predmet WHERE name = ?)
             )"""
    if con == None:
        con = get_con()
        con.execute(sql, (id_user, results, id_predmet))
        con.commit()
    else:
        con.execute(sql, (id_user, results, id_predmet))


if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from src.evaluations import dict_group
    from src.method_type import data_types
    from db.db_select import user_select_all, predmet_select_all, login_psw_select, users_select_all_ball

    users = [i["fio"] for i in user_select_all()]
    predmets = [i["name"] for i in predmet_select_all()]
    for name, value in dict_group.items():
        if name not in users:
            user_insert(name, value["возраст"], value["телефон"], value["рост"])
        if not login_psw_select(name):
            login_insert(name, value["телефон"], "user", name)
        data = users_select_all_ball(name)
        if data[0]["results"] == None:
            for k, v in value["оценки"].items():
                if k not in predmets:
                    predmet_insert(k)
                    predmets.append(k)
                for i in v:
                    ball_insert(name, i, k)

    for name, value in data_types.items():
        types_insert(name)
        for methods, des in value.items():
            typesvault_insert(name, methods, des)
