import tkinter as tk
from tkinter import messagebox
import mysql.connector

#оккно
root = tk.Tk()
root.title("Вход")
root.geometry("250x150")

tk.Label(root, text="Логин:").pack()
entry = tk.Entry(root)
entry.pack()

def check_login():
    login = entry.get()
    #подключение
    conn = mysql.connector.connect(host="localhost", database="texno_db", user="root", password="")
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM users WHERE login = %s", (login,))
    result = cursor.fetchone()
    conn.close()

    if result:
        messagebox.showinfo("ОК", "Вход выполнен!")
        show_products()
    else:
        messagebox.showerror("Ошибка", "Неверный логин")

def show_products():
    conn = mysql.connector.connect(host="localhost", database="texno_db", user="root", password="")
    cursor = conn.cursor()
    cursor.execute("SELECT name, price FROM products")
    items = cursor.fetchall()
    conn.close()
    
    #новое окно 
    win = tk.Toplevel()
    win.title("Товары")
    for item in items:
        tk.Label(win, text=f"{item[0]} - {item[1]} руб.").pack()

tk.Button(root, text="Войти", command=check_login).pack(pady=10)
root.mainloop()