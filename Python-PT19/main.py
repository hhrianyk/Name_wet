import customtkinter as ctk
from PIL import Image, ImageFilter

win = ctk.CTk()
win.title("Text Editor")
win.geometry("400x400")
ctk.set_default_color_theme("green")

original_image = Image.open("3.png")
image = original_image.copy()

image_ctk = ctk.CTkImage(light_image=image, size=(300, 200))
label_img = ctk.CTkLabel(win, image=image_ctk, text="")
label_img.pack(pady=10, padx=20)

setting_frame = ctk.CTkFrame(win)
setting_frame.pack(side="bottom", pady=10)

def update_image():
    global image_ctk
    image_ctk.configure(light_image=image)
    label_img.configure(image=image_ctk) #new #new #new 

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
    image = image.rotate(270, expand=True)
    update_image()

btn_blur = ctk.CTkButton(setting_frame, text="Blur", command=blur_image)
btn_blur.grid(row=0, column=0, padx=10, pady=10)

btn_bw = ctk.CTkButton(setting_frame, text="B/W", command=bw_image)
btn_bw.grid(row=0, column=1, padx=10, pady=10)

btn_rt = ctk.CTkButton(setting_frame, text="Rotate", command=rt_image)
btn_rt.grid(row=0, column=2, padx=10, pady=10)


win.mainloop() #new #new #new