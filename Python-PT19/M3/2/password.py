from customtkinter import *
from random import *


def generate_password():
    global password_entry
    chars = [char for char in 'qwertyuiopasdfghjklzxcvbnm']
    spec_chars = [char for char in '!@#$%^&*()_+']
    available_value = []
    result = ''
    if l_chars_btn.get():
        available_value += chars
    if up_chars_btn.get():
        available_value +=  [char.upper() for char in chars]
    if spec_chars_btn.get():
        available_value += spec_chars
    if number_chars_btn.get():
        available_value += [str(i) for i in range(0,10)]

    for i in range(diff_password):
       result += choice(available_value)


    password_entry.delete(0, 'end')
    password_entry.insert(0, result)
diff_password = 4
windom = CTk()
windom.title("Password Generator")
windom.geometry("500x500")

set_appearance_mode("dark")
set_default_color_theme("green")


password_entry = CTkEntry(windom, 220)
password_entry.grid(column=0, row=0, columnspan=3)


btn_generatr = CTkButton(windom, 220 , text="Згенерувати пароль", command=generate_password)
btn_generatr.grid(column = 4, row=0, padx = 10)

settings_frame  = CTkFrame(windom, width=350 )
settings_frame.grid(column=0, row=1)

l_chars_btn = CTkCheckBox(settings_frame, text='Малі літери', width=220)
l_chars_btn.pack(pady=5)

up_chars_btn = CTkCheckBox(settings_frame, text='Великі літери', width=220)
up_chars_btn.pack(pady=5)

spec_chars_btn = CTkCheckBox(settings_frame, text='Спеціальні символи', width=220)
spec_chars_btn.pack(pady=5)

number_chars_btn = CTkCheckBox(settings_frame, text='Числа', width=220)
number_chars_btn.pack(pady=5)

settings_frame_r = CTkFrame(windom)
settings_frame_r.grid(column=1, row=1)
count_password_chars_label = CTkLabel(settings_frame_r, text='4', width=80)
count_password_chars_label.pack(side='left', padx=20)
windom.mainloop()