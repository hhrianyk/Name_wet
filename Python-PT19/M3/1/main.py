from customtkinter import *

score = 0

def click():
    global score
    score += 1
    text.configure(text = f"Score: {score}")

window = CTk()
window.title("Logika")
window.geometry("500x500")
window.configure(fg_color = "black")



btn = CTkButton(window,  text = "Click me", text_color="white", command = click, font=("verdana", 50), fg_color = "red")
btn.pack(pady = 10)

text = CTkLabel(window, text = "Hello, LOGIKA", text_color="white", font=("verdana", 50))
text.pack(pady = 50)

btn2 = CTkButton(window,  text = "Click me", text_color="white", command = click, font=("verdana", 50), fg_color = "red")
btn2.place()

window.mainloop()
