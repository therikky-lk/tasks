from tkinter import *
from tkinter import ttk
from tkinter.messagebox import showerror, showwarning, showinfo

from db.db_con import get_con
from db.db_select import *
from db.db_delete import delete_ball
from db.db_insert import ball_insert, predmet_insert
from db.db_update import update_method, update_user_info
from tkinter import filedialog

def winTop(data_note='user'):
    win = Tk()
    win.title('Прасолов-Бобовников')
    win.geometry('600x350')
    info_user = {'возраст': 'age', 'телефон': 'phone', 'рост': 'height', 'оценки': 'results'}

    def selected(event):
        s = [i for i in info_user]
        comboboxInfo.config(values=s)
        comboboxInfo.set('')
        editor.delete('1.0', END)

    def selected2(event):
        selection = comboboxType.get()
        s = [i['metods'] for i in name_method_select(selection)]
        comboboxWork.config(values=s)
        comboboxWork.set('')
        editor2.delete('1.0', END)

    def selected3(event):
        selection = comboboxName.get()
        key = comboboxInfo.get()
        editor.delete('1.0', 'end')
        data = users_select_all_ball(selection)
        if not data:
            return
        if key == 'оценки':
            predmet = ''
            for i in data:
                if i['name'] == None:
                    return
                if predmet != i['name']:
                    if predmet != '':
                        editor.insert(END, '\n')
                    predmet = i['name']
                    editor.insert(END, predmet + ':')
                editor.insert(END, ' ' + i['results'])
        else:
            value = data[0][info_user[key]]
            editor.insert(END, value)

    def selected4(event):
        key = comboboxWork.get()
        value = info_name_method_select(key)
        editor2.delete('1.0', 'end')
        if value:
            editor2.insert('end', value[0]['des'])

    def update():
        selection = comboboxName.get()
        key = comboboxInfo.get()
        text_get = editor.get('1.0', 'end-1c')
        if data_note != 'admin':
            showwarning("Ошибка", "Вы не можете изменять данные, так как не являетесь администратором")
            return
        if key == '' or text_get == '':
            return
        if key == 'оценки':
            d = {}
            for stroka in text_get.split('\n'):
                if stroka == '':
                    continue
                # Пример строки: физика: 5 4 3
                s = stroka.split(':')
                if len(s) != 2:
                    showerror("Ошибка", "Пример: физика: 5 4 3")
                    return
                predmet = s[0].strip()
                ball = s[1].split()
                if predmet == '' or predmet in d or ball == []:
                    showerror("Ошибка", "Проверьте предмет и оценки")
                    return
                for i in ball:
                    if i not in ['1', '2', '3', '4', '5']:
                        showerror("Ошибка", "Введите оценки от 1 до 5 через пробел")
                        return
                d[predmet] = ball
            if d == {}:
                return
            name_predmet = [i['name'] for i in predmet_select_all()]
            try:
                with get_con() as con:
                    delete_ball(selection, con)
                    for predmet in d:
                        if predmet not in name_predmet:
                            predmet_insert(predmet, con)
                        for i in d[predmet]:
                            ball_insert(selection, i, predmet, con)
            except Exception as e:
                showerror("Ошибка", e)
                return
        else:
            update_user_info(info_user[key], text_get, selection)

    def update2():
        key = comboboxWork.get()
        text_get = editor2.get('1.0', 'end-1c')
        if key != '':
            update_method(text_get, key)

    def mes():
        showinfo(title="Информация", message="ТОП ПРОГА!")
    def mes2():
        showinfo(title="Информация", message="BE LIKE РУКОВОДСТВО!")

    def exitLol():
        win.destroy()

    def get_current_editor():
        focused_name = notebook.index(notebook.select())
        if focused_name == 0:
            return editor
        else:
            return editor2

    def op():
        try:
            filepath = filedialog.askopenfilename(
                title="открыть",
                filetypes=[("просто", "*.*"), ("Текстовые", "*.txt")]
            )
            if filepath:
                with open(filepath, "r") as file:
                    content = file.read()

                target_editor = get_current_editor()
                target_editor.delete('1.0', END)
                target_editor.insert(END, content)
        except Exception as e:
            showerror(title="ашипка", message=e)

    def sav():
        try:
            filepath = filedialog.asksaveasfilename(
                title="сохранить как",
                defaultextension=".txt",
                filetypes=[("текстовые", "*.txt"), ("просто", "*.*")]
            )
            if filepath:
                target_editor = get_current_editor()
                content = target_editor.get('1.0', END)
                with open(filepath, "w") as file:
                    file.write(content)
                showinfo(title="сохранено", message="сохранён")
        except Exception as e:
            showerror(title="ашипка", message=e)

    file_menu = Menu(tearoff=0)
    file_menu.add_command(label='Открыть', command=op)
    file_menu.add_command(label='Сохранить', command=sav)
    file_menu.add_command(label='Выход', command=exitLol)

    good_info = Menu(tearoff=0)
    good_info.add_command(label='О программе', command=mes)
    good_info.add_command(label='Руководство пользователя', command=mes2)

    main_m = Menu(tearoff=0)
    main_m.add_cascade(label='Файл', menu=file_menu, command=mes2)
    main_m.add_cascade(label='Справка', menu=good_info)

    win.config(menu=main_m)
    win.option_add("*tearOff", FALSE)

    notebook = ttk.Notebook()
    notebook.pack(expand=True, fill=BOTH)

    frame1 = ttk.Frame(notebook)
    frame1.pack(expand=True, fill=BOTH)

    frame2 = ttk.Frame(notebook)
    frame2.pack(expand=True, fill=BOTH)

    notebook.add(frame1, text="Оценки")
    notebook.add(frame2, text="Методы")

    comboboxName = ttk.Combobox(frame1, values=[i["fio"] for i in user_select_all()], state="readonly", justify=LEFT)
    comboboxName.pack(anchor=S, pady=5)
    comboboxName.bind("<<ComboboxSelected>>", selected)

    comboboxInfo = ttk.Combobox(frame1, state="readonly", justify=CENTER)
    comboboxInfo.pack(anchor=S, pady=10)
    comboboxInfo.bind("<<ComboboxSelected>>", selected3)

    comboboxType = ttk.Combobox(frame2, values=[i["name"] for i in type_select_all()], state="readonly", justify=LEFT)
    comboboxType.pack(anchor=S, pady=5)
    comboboxType.bind("<<ComboboxSelected>>", selected2)

    comboboxWork = ttk.Combobox(frame2, state="readonly", justify=CENTER)
    comboboxWork.pack(anchor=S, pady=10)
    comboboxWork.bind("<<ComboboxSelected>>", selected4)

    editor = Text(frame1, height=9, bg='#fdeebf')
    editor.pack(fill=X, expand=1)

    editor2 = Text(frame2, height=9, bg='#fdeebf')
    editor2.pack(fill=X, expand=1)

    ban = ttk.Button(frame1, text='Обновить', command=update)
    ban.pack(anchor=S, pady=10)

    bantik = ttk.Button(frame2, text='Обновить', command=update2)
    bantik.pack(anchor=S, pady=10)
    win.mainloop()
