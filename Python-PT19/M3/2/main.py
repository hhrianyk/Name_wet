from customtkinter import *

count = 0
costUpg = 100
upgrade = 0
def click():
    global count
    count += 1 + upgrade
    text.configure(text=f"Logik: {count}", width=count, height=count)

def UPGCilick():
    global upgrade, costUpg, count
    if count >= costUpg:
        upgrade += 1
        text.configure(text=f"Logik: {count}", width=count, height=count)
        count -= costUpg
        costUpg *= 2


window = CTk()
window.geometry("500x500")
window.title("Logika")
window.configure(fg_color="#123456")

btn = CTkButton(window,command=click, text= "Отримати логіки", text_color="Yellow", fg_color="black",font=("Arial", 16, "bold"), width=50, height=60)
btn.pack(pady=50)


text = CTkLabel(window,text= "HELLLO, LOGIKA",text_color="Yellow",fg_color="green",font=("verdana", 22, "bold"),width=50, height=60)
text.place(x=200, y=100)


btn2 = CTkButton(window, command=UPGCilick, text= "UPGRAIDER", text_color="BLACK", fg_color="white",font=("Arial", 33, "bold"), width=50, height=60)
btn2.pack()

window.mainloop()
