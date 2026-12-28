import random
import tkinter as tk
from tkinter import messagebox as msg

reshte = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
def tolid_tasadofi():
  
    tedad = int(numEntrytedadadad.get())
    if tedad<=0:
      return""
    list1 = []
    for i in range(tedad ):
      list1.append(random.choice(reshte))
    return list1
def tolid_adad():
  list2 = tolid_tasadofi()
  adadlist = "".join(list2)
  adadtasadofi.config(text=adadlist)
def pakkardn():
  
  numEntrytedadadad.delete(0,tk.END)
  adadtasadofi.config(text="")
  

password_tk = tk.Tk()
password_tk.title("تولید تصادفی")

tk.Label(password_tk, text="تعداد حروف ").grid(row=1, column=2)
numEntrytedadadad = tk.Entry(password_tk)
numEntrytedadadad.grid(row=1, column=1)

tk.Label(password_tk, text=":رمز تولید شده").grid(row=3, column=4)
adadtasadofi = tk.Label(password_tk, text="")
adadtasadofi.grid(row=3, column=1)



btn = tk.Button(password_tk, text="تولید رمز ", command=tolid_adad)
btn.grid(row=2, column=1)

btn1 = tk.Button(password_tk, text="پاک کردن", command=pakkardn)
btn1.grid(row=2, column=2)

password_tk.mainloop()