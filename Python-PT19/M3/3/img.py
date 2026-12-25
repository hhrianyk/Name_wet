from PIL import Image


img = Image.open("3.png")
#img.show()

print(img.format)
print(img.mode)
print(img.size)
from customtkinter import *
window = CTk()
window.geometry("400x400")

ctk_img = CTkImage(img, size=(200, 100))
label = CTkLabel(window, image=ctk_img, text="")
label.pack()

CTkButton(window, image=ctk_img, text="").pack()

window.mainloop()



