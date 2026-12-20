try:
    from .db_con import get_con
except ImportError:
    from db_con import get_con

def delete_ball(fio, con=None):
    sql = "DELETE FROM ball WHERE id_user = (SELECT MIN(id) FROM users WHERE fio = ?)"
    if con == None:
        con = get_con()
        con.execute(sql, (fio,))
        con.commit()
    else:
        con.execute(sql, (fio,))
