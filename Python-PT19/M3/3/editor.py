from customtkinter import *
from PIL import Image, ImageFilter

win = CTk()
win.title("Text Editor")
win.geometry("400x400")
set_default_color_theme("green")

original_image = Image.open("3.png")
image = original_image.copy()

image_ctk = CTkImage( light_image=image,    size=(300, 200))
label_img = CTkLabel(  win,    image=image_ctk,    text="")
label_img.pack( padx=10,    pady=10)

setting_frame = CTkFrame( win)
setting_frame.pack( side= "bottom", pady=10)

def update_image():
    global image
    image_ctk.configure(light_image=image)
    label_img.configure(image=image_ctk)

def blur_image():
    global image
    image = image.filter(ImageFilter.BLUR)
    update_image()

def bw_image():
    global image
    image = image.convert("L")
    update_image()
def rt_image():
    global image
    image = image.rotate(90, expand=True)
    update_image()

btn_blur = CTkButton( setting_frame, text="Блюр",    command=blur_image)
btn_blur.grid(    row=0,    column=2,    padx=10,    pady=10)

btn_bw = CTkButton( setting_frame, text="Ч/Б",    command=bw_image)
btn_bw.grid(    row=0,    column=3,    padx=10,    pady=10)

btn_rt = CTkButton( setting_frame, text="Поворот",    command=rt_image)
btn_rt.grid(    row=0,    column=1,    padx=10,    pady=10)

win.mainloop()