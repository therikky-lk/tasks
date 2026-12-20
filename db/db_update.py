import sqlite3
try:
    from .db_con import get_con
except ImportError:
    from db_con import get_con

def update_method(new_info, name):
    try:
        con = get_con()
        with con:
            c = con.cursor()
        c.execute(
                '''
                UPDATE types_vault SET des = ?
                WHERE metods = ?
                ''',
            (new_info, name,)
        )
        con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite update_method", error)

def update_user_info(column, info, fio):
    if column not in ("age", "phone", "height"):
        return
    try:
        con = get_con()
        with con:
            c = con.cursor()
        c.execute(
                f'UPDATE users SET {column} = ? WHERE fio = ?',
            (info, fio,)
        )
        con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite update_user_info", error)
