from customtkinter import *
from PIL import Image, ImageFilter

# ----------------------------
# Налаштування вікна
# ----------------------------
win = CTk()
win.geometry("600x500")
win.title("EDITOR")

set_default_color_theme("green")

# ----------------------------
# Початкове зображення
# ----------------------------
original_image = Image.open("3.png")
image = original_image.copy()

# ----------------------------
# Функція оновлення зображення
# ----------------------------
def update_image():
    global image
    image_ctk.configure(light_image=image)
    label_img.configure(image=image_ctk)

# ----------------------------
# Вибір зображення
# ----------------------------
def open_image():
    global image
    global original_image

    file_path = filedialog.askopenfilename(
        title="Виберіть зображення",
        filetypes=[
            ("Зображення", "*.png *.jpg *.jpeg *.bmp *.webp"),
            ("PNG", "*.png"),
            ("JPEG", "*.jpg *.jpeg"),
            ("Усі файли", "*.*")
        ]
    )

    if file_path:
        original_image = Image.open(file_path)
        image = original_image.copy()

        update_image()

# ----------------------------
# Функції редагування
# ----------------------------
def rotate_image():
    global image
    image = image.rotate(90, expand=True)
    update_image()

def blur_image():
    global image
    image = image.filter(ImageFilter.BLUR)
    update_image()

def black_white_image():
    global image
    image = image.convert("L")
    update_image()

def reset_image():
    global image
    image = original_image.copy()
    update_image()

# ----------------------------
# Відображення зображення
# ----------------------------
image_ctk = CTkImage( light_image=image,    size=(300, 200))
label_img = CTkLabel(  win,    image=image_ctk,    text="")
label_img.pack( padx=10,    pady=10)

# ----------------------------
# Панель кнопок
# ----------------------------
settings_frame = CTkFrame(win)
settings_frame.pack(side="bottom",pady=10)

# Відкрити
btn_open = CTkButton(settings_frame,text="Відкрити",command=open_image)
btn_open.grid(row=0,column=0,padx=10, pady=10)

# Поворот
btn_rotate = CTkButton( settings_frame,    text="Поворот 90°",    command=rotate_image)
btn_rotate.grid(row=0,    column=1,    padx=10,pady=10)

# Блюр
btn_blur = CTkButton( settings_frame, text="Блюр",    command=blur_image)
btn_blur.grid(    row=0,    column=2,    padx=10,    pady=10)

# Чорно-біле
btn_bw = CTkButton(    settings_frame,    text="Ч/Б",    command=black_white_image)
btn_bw.grid(    row=0,    column=3,    padx=10,    pady=10)

# Скинути
btn_reset = CTkButton(settings_frame,    text="Скинути",    command=reset_image)
btn_reset.grid(row=1,    column=0,    padx=10,    pady=10)

# ----------------------------
# Запуск
# ----------------------------
win.mainloop()