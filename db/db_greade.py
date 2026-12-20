from db_con import get_con

def users():
    con = get_con()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
fio TEXT NOT NULL,
age INTEGER NOT NULL,
phone TEXT NOT NULL,
height INTEGER NOT NULL
)
    ''')

    con.commit()

def ball():
    con = get_con()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS ball(
id INTEGER PRIMARY KEY AUTOINCREMENT,
id_user INTEGER NOT NULL,
results TEXT,
id_predmet INTEGER NOT NULL,
FOREIGN KEY (id_predmet) REFERENCES predmet(id),
FOREIGN KEY (id_user) REFERENCES users(id)
)
    ''')

    con.commit()

def predmet():
    con = get_con()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS predmet(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL
);
    ''')

    con.commit()

def login_note():
    con = get_con()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS login_note(
id INTEGER PRIMARY KEY AUTOINCREMENT,
login TEXT NOT NULL,
psw TEXT,
note TEXT,
id_user INTEGER NOT NULL,
FOREIGN KEY (id_user) REFERENCES users(id)
)
    ''')

    con.commit()

def types_vault():
    con = get_con()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS types_vault(
id INTEGER PRIMARY KEY AUTOINCREMENT,
id_metods INTEGER NOT NULL,
metods TEXT NOT NULL UNIQUE,
des TEXT NOT NULL,
FOREIGN KEY (id_metods) REFERENCES types(id)
)
    ''')

    con.commit()

def types():
    con = get_con()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS types(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL UNIQUE
);
    ''')

    con.commit()

if __name__ == "__main__":
    pass
#    users()
#    ball()
#    predmet()
#    login_note()
#    types_vault()
#    types()
