from customtkinter import *
from PIL import Image

class Login(CTk):
    def __init__(self):
        super().__init__()
        self.title('Login')
        self.geometry('700x400')
        self.resizable(True, False)

        # --- Ліва частина
        self.left_frame = CTkFrame(self)
        self.left_frame.pack(side="left", fill = "both")

        img_ctk  = CTkImage(light_image=Image.open("bg.png"), size = (450,400))
        self.image_label = CTkLabel(self.left_frame, image=img_ctk, text = "WELCOME", font = ("verdana",60, "bold" ), text_color = "white")
        self.image_label.pack()

        # --- Права частина
        main_font = ("Helvetica", 20, "bold")
        self.right_frame = CTkFrame(self, fg_color="white")
        self.right_frame.pack_propagate(False)
        self.right_frame.pack(side="right", fill = "both", expand = True)

        CTkLabel(self.right_frame, text= "LOGITALK", font=main_font, text_color = "#6754cc").pack(pady=60)
        self.name_entry = CTkEntry(self.right_frame, placeholder_text='☻ ім`я',
                                   height=40, font=main_font, corner_radius=25, fg_color='#eae6ff',
                                   border_color='#eae6ff',
                                   text_color='#6753cc', placeholder_text_color='#6753cc')
        self.name_entry.pack(fill='x', padx=10)


Login().mainloop()