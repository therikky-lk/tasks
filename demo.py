import os
import runpy
import sys

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'db')
sys.path.insert(0, path)
from db_greade import users, predmet, ball, types, types_vault, login_note
from db.db_insert import user_insert, login_insert

if os.path.exists(os.path.join(path, 'code.db')):
    print('База code.db уже существует. Данные не изменены.')
else:
    users()
    predmet()
    ball()
    types()
    types_vault()
    login_note()
    user_insert('admin', 20, '00000000000', 180)
    login_insert('admin', 'demo', 'admin', 'admin')
    runpy.run_path(os.path.join(path, 'db_insert.py'), run_name='__main__')
