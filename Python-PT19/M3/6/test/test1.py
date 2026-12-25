from socket import socket, AF_INET, SOCK_STREAM

from customtkinter import *
ScalingTracker.deactivate_automatic_dpi_awareness = True


class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry('400x300')
        self.label = None

        # --- БОКОВЕ МЕНЮ ---
        self.menu_frame = CTkFrame(self,width=30,height=300)
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(x=0,y=0)

        self.is_show_menu = False
        self.speed_anim_menu = -5
        # --- КНОПКА ВІДКРИВАННЯ МЕНЮ
        self.btn = CTkButton(self, text='▶️', command=self.toggle_show_menu, width=30)
        self.btn.place(x=0,y=0)

        # --- ОСНОВНА ЧАСТИНА ЧАТУ
        self.chat_field = CTkScrollableFrame(self, fg_color="yellow")
        self.chat_field.place(x=0,y=0)

        self.message_entry = CTkEntry(self, placeholder_text="Ваше повідомлення", height=40)
        self.message_entry.place(x=0,y=0)

        self.send_btn = CTkButton(self,text=">",width=40,height=40, command=self.send_message)
        self.send_btn.place(x=0,y=40)

        # Домашня робота. Розібратися як запускати
        self.username = 'George'
        try:
            self.sock = socket(AF_INET, SOCK_STREAM)
            self.sock.connect(('localhost', 8080))
            hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату!\n"
            self.sock.send(hello.encode('utf-8'))
            # threading.Thread(target=self.recv_message, daemon=True).start()
        except Exception as e:

            self.add_message(f"Не вдалося підключитися до сервера: {e}")

        # Запускаємо адаптивне компонування
        self.adaptive_ui()


    # --- ЛОГІКА ПЕРЕМИКАННЯ МЕНЮ ---
    def toggle_show_menu(self):
        if self.is_show_menu:
            self.is_show_menu = False
            self.speed_anim_menu *= -1
            self.btn.configure(text='▶️')
            self.show_menu()

            # Видаляємо внутрішні віджети, коли меню згортається
            if self.label and self.entry:
                self.label.destroy()
                self.entry.destroy()
                self.save_button.destroy()

        else:
            self.is_show_menu = True
            self.speed_anim_menu *= -1
            self.btn.configure(text='◀️')
            self.show_menu()

            self.label = CTkLabel(self.menu_frame, text='Імʼя')
            self.label.pack(pady=30)
            self.entry = CTkEntry(self.menu_frame)
            self.entry.pack()
            # Кнопка збереження
            self.save_button = CTkButton(self.menu_frame, text="Зберегти", command=self.save_name)
            self.save_button.pack()

    # --- АНІМАЦІЯ ВІДКРИТТЯ/ЗАКРИТТЯ МЕНЮ ---
    def show_menu(self):
        self.menu_frame.configure(width=self.menu_frame.winfo_width()+self.speed_anim_menu)
        if self.menu_frame.winfo_width()<=200 and self.is_show_menu:
            self.after(10, self.show_menu)
        elif self.menu_frame.winfo_width()>=40 and self.is_show_menu == False:
            self.after(10, self.show_menu)

    # --- АДАПТИВНЕ КОМПОНУВАННЯ ---
    def adaptive_ui(self):
        # Висота меню завжди дорівнює висоті вікна
        self.menu_frame.configure(height=self.winfo_height())

        #-- основна частина
        self.chat_field.place(x=self.menu_frame.winfo_width())
        self.chat_field.configure(
            width=self.winfo_width()-self.menu_frame.winfo_width()-20,
            height=self.winfo_height()-self.send_btn.winfo_height()
        )
        # Кнопка "Надіслати" фіксується у правому нижньому куті
        self.send_btn.place(x=self.winfo_width() - self.send_btn.winfo_width(), y=self.winfo_height() - self.send_btn.winfo_height())

        self.message_entry.place(x=self.menu_frame.winfo_width(), y=self.send_btn.winfo_y())
        self.message_entry.configure(
            width=self.winfo_width() - self.menu_frame.winfo_width() - self.send_btn.winfo_width()
        )

        self.after(50, self.adaptive_ui)

    # --- ЗБЕРЕЖЕННЯ ІМЕНІ
    def save_name(self):
        pass

    # --- Відображення повідомлення
    def add_message(self, message, img=None, color ='grey',anchor='w' ):
        pass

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
win = MainWindow()
win.mainloop()
