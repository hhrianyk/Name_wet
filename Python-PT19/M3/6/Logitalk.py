from customtkinter import *
ScalingTracker.deactivate_automatic_dpi_awareness = True

class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("400x300")
        self.title("Logitalk")
        self.label = None

        # --- БОКОВЕ МЕНЮ ---
        self.menu_frame = CTkFrame(self,width=30,height=300)
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(x=0,y=0)

        self.is_show_menu = False
        self.speed_anim_menu = -20

        # Кнопка для відкриття/закриття меню
        self.btn = CTkButton(self, text='▶️', command=self.toggle_show_menu, width=30)
        self.btn.place(x=0, y=0)

        # --- ОСНОВНА ЧАСТИНА ЧАТУ ---
        self.chat_field = CTkScrollableFrame(self, fg_color="black")
        self.chat_field.place(x=0, y=0)

        self.message_entry = CTkEntry(self,placeholder_text="ВВеди текст")
        self.message_entry.place(x=0, y=0)

        self.send_button = CTkButton(self, text = ">",width=40, height=40)
        self.send_button.place(x=0, y=50)

        # Запускаємо адаптивне компонування
        self.adaptive_ui()
        self.add_message("Програму запущено", color = 'green', anchor='n')

        #Домашня робота, зробити щоб працювало
        self.username = 'George'
        try:
            self.sock = socket(AF_INET, SOCK_STREAM)
            self.sock.connect(('localhost', 8080))
            hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату!\n"
            self.sock.send(hello.encode('utf-8'))
            threading.Thread(target=self.recv_message, daemon=True).start()
            self.add_message(f"Успішне підключення", color="blue", anchor='n')
        except Exception as e:
            self.add_message(f"Не вдалося підключитися до сервера: {e}", color="red", anchor='n')


    # --- ЛОГІКА ПЕРЕМИКАННЯ МЕНЮ ---
    def toggle_show_menu(self):
        if self.is_show_menu:
            self.is_show_menu = False
            self.speed_anim_menu *= -1
            self.btn.configure(text='◀️')
            self.show_menu()

            self.label.destroy()
            self.btn_name.destroy()
            self.entry.destroy()

        else:
            self.is_show_menu = True
            self.speed_anim_menu *= -1
            self.btn.configure(text='▶️')
            self.show_menu()

            self.label = CTkLabel(self.menu_frame, text="Name")
            self.label.pack(pady=30)
            self.entry = CTkEntry(self.menu_frame, placeholder_text="Введи нове імя")
            self.entry.pack()
            self.btn_name = CTkButton(self.menu_frame, text = "Save Name", command=self.save_name)
            self.btn_name.pack()



    # --- АНІМАЦІЯ ВІДКРИТТЯ/ЗАКРИТТЯ МЕНЮ ---
    def show_menu(self):
        self.menu_frame.configure(width=self.menu_frame.winfo_width()+self.speed_anim_menu)
        if not self.menu_frame.winfo_width() >= 200 and self.is_show_menu:
            self.after(10, self.show_menu)
        elif self.menu_frame.winfo_width() >= 60 and  not self.is_show_menu:
            self.after(10, self.show_menu)

    # --- АДАПТИВНЕ КОМПОНУВАННЯ ---
    def adaptive_ui(self):
        # Висота меню завжди дорівнює висоті вікна
        self.menu_frame.configure(height=self.winfo_height())

        self.chat_field.place(x = self.menu_frame.winfo_width())
        self.chat_field.configure(
            width=self.winfo_width() - self.menu_frame.winfo_width() - 20,
            height=self.winfo_height() - 40
        )

        self.send_button.place(x = self.winfo_width() - 40, y = self.winfo_height()- 40)
        self.message_entry.place(x = self.menu_frame.winfo_width(), y = self.send_button.winfo_y())

        self.message_entry.configure(height=self.send_button.winfo_height(),
                                     width = self.winfo_width() - self.send_button.winfo_width()-self.menu_frame.winfo_width())


        self.after(50, self.adaptive_ui)


    # --- ЗБЕРЕЖЕННЯ ІМЕНІ
    def save_name(self):
        pass

    # --- Відображення повідомлення
    def add_message(self, message, img=None, color ='grey',anchor='w' ):
        message_frame = CTkFrame(self.chat_field, fg_color=color)
        message_frame.pack(pady=5, anchor=anchor)
        wrapleng_size = self.winfo_width() - self.menu_frame.winfo_width()-40
        if not img:
            CTkLabel(message_frame, text=message, wraplength=wrapleng_size,
                     text_color='white', justify='left').pack(padx=10, pady=5)
        else:
            CTkLabel(message_frame, text=message, wraplength=wrapleng_size,
                     text_color='white', image=img, compound='top',
                     justify='left').pack(padx=10, pady=5)


    # --- Надсилання повідомлення
    def send_message(self):
        pass

    # --- Підключення для отримання повідомлення
    def recv_message(self):
        pass

    # --- Підключення для відображення повідомлення
    def handle_line(self, line):
        pass

    # --- Підключення для відправки картинок
    def open_image(self):
            pass

# --- ЗАПУСК ---
app = MainWindow()
app.mainloop()