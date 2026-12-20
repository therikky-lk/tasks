from tkinter import *
from tkinter import ttk
from tkinter.messagebox import showerror, showwarning, showinfo, askretrycancel

import os
import sys

path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, path)
from db.db_select import user_select_all, login_psw_select_one
from src.pr10_13_prasolov_bobovnikov import winTop

def check_login():
    username = entor.get()
    password = entor2.get()
    data_login = [i["fio"] for i in user_select_all()]
    if username in data_login:
        data = login_psw_select_one(username)
        if data:
            data_psw = data[0]["psw"]
            data_note = data[0]["note"]
            if password == data_psw and data_note in ('admin', 'user'):
                if data_note == 'admin':
                    showinfo("Вход выполнен", "добро пожаловать администратор")
                else:
                    showinfo("Вход выполнен", "добро пожаловать пользователь")
                root.destroy()
                winTop(data_note)
                return
    if askretrycancel("Ошибка", "Неверный логин или пароль. Повторить попытку?"):
        otmena()

def vhod():
    check_login()

def otmena():
   entor.delete(0, END)
   entor2.delete(0, END)

root = Tk()
root['bg'] = '#2d3e50'
root.title('Вход в систему')
root.geometry('450x300')

mainT = ttk.Label(root, text='🔐 Авторизация', background='#2d3e50', font=('Arial', 20), foreground='#ffffff')
mainT.pack(anchor=S, padx=10, pady=10)

frame2 = Frame(root, bg="#2d3e50")
logI = PhotoImage(file=os.path.join(path, 'img', 'login.png'))
logP = PhotoImage(file=os.path.join(path, 'img', 'psw.png'))

labelP = Label(frame2, image=logI)
labelP.grid(row=0, column=0, sticky='w', padx=5, pady=5)

entor = ttk.Entry(frame2, width=37)
entor.grid(row=0, column=1, sticky='w', padx=5, pady=5)

labelLog = Label(frame2, image=logP)
labelLog.grid(row=1, column=0, sticky='w', padx=5, pady=35)

entor2 = ttk.Entry(frame2, width=37, show='*')
entor2.grid(row=1, column=1, sticky='w', padx=5, pady=35)

frame = Frame(root, bg='#2d3e50')

baton = Button(frame, text='Отмена', bg='#808a8d', command=otmena, width=12, font=('Arial', 14), foreground='#ffffff')
baton.grid(row=0, column=0, padx=10)

BINO = Button(frame, text='Войти', bg='#e84c3d', command=check_login, width=12, font=('Arial', 14), foreground='#ffffff')
BINO.grid(row=0, column=1, padx=10)

frame.pack(side=BOTTOM, pady=25)

frame2.pack(side=BOTTOM, padx=5, pady=5)

root.mainloop()
