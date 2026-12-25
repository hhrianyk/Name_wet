from customtkinter import*
from PIL import Image
from socket import*
import threading
import base64
import io



class Login(CTk):
    def __init__(self):
        # --- Вікно --- #
        super().__init__()
        self.sizes = {
            "phone":{
                "min":{
                    "width":320
                },
                "max":{
                    "width":600
                }
            },
            "tablet":{
                "min": {
                    "width": 601
                },
                "max": {
                    "width": 1024
                }
            }
        }

        self.geometry(f"{self.sizes['phone']['min']['width']}x480")
        self.configure(fg_color="#131428")
        self.title("Авторизація у LOGITALK")

        # --- Авторизація --- #
        self.font=("Poppins",30,"bold")
        self.second_font=("Poppins",13,"bold")

        self.istablet = False
        self.isphone = False
        self.name_user = None
        self.password_user = None

        self.right_frame = CTkFrame(
            self,
            corner_radius=0,
            fg_color="transparent"
        )

        self.form_container = CTkFrame(
            self.right_frame,
            fg_color="transparent"
        )
        self.form_container.pack(expand=True, fill="both", padx=25)

        self.bg_image = CTkImage(
            light_image=Image.open("fon.png"),
            size=(400,480)
        )

        self.left_frame = CTkFrame(
            self,
            corner_radius=0,
            fg_color="transparent"
        )

        self.left_frame.pack_propagate(False)
        self.right_frame.pack_propagate(False)

        self.bg_label = CTkLabel(
            self.left_frame,
            image=self.bg_image,
            text=""
        )
        self.bg_label.pack(expand=True, fill="both")

        self.right_frame.pack()

        icon = CTkImage(
            light_image=Image.open("icon.png"),
            size=(100, 100)
        )
        self.icon_label = CTkLabel(
            self.form_container,
            image=icon,
            text="",
            corner_radius=0
        )
        self.icon_label.pack(pady=20)

        self.first_text = CTkLabel(
            self.form_container,
            text="Welcome Back",
            font= self.font
        )

        self.first_text.pack(
            fill="x",
            padx=10
        )
        self.second_text = CTkLabel(
            self.form_container,
            text="Connect with the people who matter most.",
            font=self.second_font,
            text_color="#9691A8"
        )

        self.second_text.pack(
            fill="x"
        )

        self.user_name_text = CTkLabel(
            self.form_container,
            font=self.second_font,
            text="User name",
            anchor="w"
        )

        self.user_name_text.pack(
            fill="x",
            pady=(20,0)
        )

        self.user_name = CTkEntry(
            self.form_container,
            width=120,
            height=40,
            placeholder_text="Name",
            placeholder_text_color="#9691A8",
            fg_color="#0D0C1A",
            border_color="#6C3CE6",
            border_width=1
        )

        self.user_name.pack(
            fill="x"
        )

        self.password_text = CTkLabel(
            self.form_container,
            text="Password",
            font=self.second_font,
            anchor="w"
        )

        self.password_text.pack(
            fill="x",
            pady=(20,0)
        )

        self.pass_text_frame = CTkFrame(
            self.form_container,
            fg_color="transparent"
        )

        self.pass_text_frame.pack(
            fill="x"
        )

        self.password = CTkEntry(
            self.pass_text_frame,
            width=120,
            height=40,
            placeholder_text="🔒 password",
            placeholder_text_color="#9691A8",
            fg_color="#0D0C1A",
            border_color="#6C3CE6",
            border_width=1,
            show="*"
        )

        self.password.pack(
            side="left",
            expand=True,
            fill="x"
        )

        self.toggle_btn = CTkButton(
            self.pass_text_frame,
            text="Show",
            width=70,
            command=self.toggle_password
        )
        self.toggle_btn.pack(side="right", padx=(5, 0))

        self.login_btn = CTkButton(
            self.form_container,
            width=120,
            height=40,
            text="Log In ➙",
            fg_color="#6139B3",
            command=self.goto_chat
        )

        self.login_btn.pack(
            fill="x",
            pady=(20,0)
        )

        self.bind("<Configure>", self.check_size)

    def toggle_password(self):
        if self.password.cget("show") == "*":
            self.password.configure(show="")
            self.toggle_btn.configure(text="Hide")
        else:
            self.password.configure(show="*")
            self.toggle_btn.configure(text="Show")

        self.password.focus()

    def check_size(self, event=None):
        if event and event.widget != self:
            return

        self.window_width = self.winfo_width()
        self.window_height = self.winfo_height()

        if self.window_width <= self.sizes["phone"]["max"]["width"]:
            if not self.isphone:
                self.isphone = True
                self.istablet = False

                self.left_frame.pack_forget()
                self.right_frame.pack_forget()
                self.right_frame.pack(expand=True, fill="both")

        else:
            if not self.istablet:
                self.istablet = True
                self.isphone = False

                self.right_frame.pack_forget()
                self.left_frame.pack(side="left", fill="y")
                self.right_frame.pack(side="right", fill="y")

            left_w = int(self.window_width * 0.6)
            right_w = self.window_width - left_w

            self.left_frame.configure(width=left_w)
            self.right_frame.configure(width=right_w)

            if left_w > 10 and self.window_height > 10:
                self.bg_image.configure(size=(left_w, self.window_height))

    def goto_chat(self):
        self.name_user = self.user_name.get()
        self.password_user = self.password.get()

        if self.name_user and self.password_user:
            self.destroy()
            chat_window = Chat(self.name_user,self.password_user)
            chat_window.mainloop()

class Chat(Login):
    def __init__(self,name_user,password_user):
        super().__init__()

        self.name_user = name_user
        self.password_user = password_user

        self.geometry("400x300")
        self.title("Logitalk")
        self.label=None

        # --- Бокове меню --- #
        self.menu_frame = CTkFrame(
            self,
            width=30,
            height=300,
            fg_color="#0D0C1A"
        )
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(
            x=0,
            y=0
        )

        self.is_show_menu = False
        self.speed_anim_menu = -20

        # Кнопка для відкриття/закриття меню
        self.btn = CTkButton(self,
                             text='▶️',
                             command=self.toggle_show_menu,
                             width=30,
                             fg_color="#6139B3"
                             )
        self.btn.place(
            x=0,
            y=0
        )

        self.chat_field = CTkScrollableFrame(
            self,
            fg_color="#131428"
        )
        self.chat_field.place(
            x=0,
            y=0
        )

        self.message_entry = CTkEntry(
            self,
            placeholder_text="Введи текст",
            fg_color="#0D0C1A",
            border_color="#0D0C1A",
            border_width=1
        )
        self.message_entry.place(
            x=0,
            y=0
        )
        self.send_button = CTkButton(
            self,
            text="▶️",
            width=28,
            height=28,
            fg_color="#6139B3",
            command=self.send_message
        )
        self.send_button.place(
            x=0,
            y=50
        )

        # Запускаємо адаптивне компонування
        self.open_img_button = CTkButton(
            self,
            text='📌',
            width=28,
            height=28,
            command=self.open_image
        )
        self.open_img_button.place(x=0,y=0)
        self.adaptive_ui()
        self.add_message("Програму запущено", color="green", anchor="n")

        # Домашня робота, зробити щоб працювало
        self.username = self.name_user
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
            self.btn.configure(text='▶')
            self.show_menu()

            self.label.destroy()
            self.entry.destroy()
            self.btn_name.destroy()
        else:
            self.is_show_menu = True
            self.speed_anim_menu *= -1
            self.btn.configure(text='️◀️️')
            self.show_menu()

            self.label = CTkLabel(
                self.menu_frame,
                text="Ім`я"
            )
            self.label.pack(
                pady=30
            )
            self.entry = CTkEntry(
                self.menu_frame,
                placeholder_text="Введи нове ім`я"
            )
            self.entry.pack(
                pady=(30, 0)
            )
            self.btn_name = CTkButton(
                self.menu_frame,
                text="Зберегти ім`я",
                command=self.save_name
            )
            self.btn_name.pack()

    # --- АНІМАЦІЯ ВІДКРИТТЯ/ЗАКРИТТЯ МЕНЮ ---
    def show_menu(self):
        self.menu_frame.configure(width=self.menu_frame.winfo_width() + self.speed_anim_menu)

        if not self.menu_frame.winfo_width() > 200 and self.is_show_menu:
            self.after(5, self.show_menu)
        elif self.menu_frame.winfo_width() >= 60 and not self.is_show_menu:
            self.after(5, self.show_menu)

    # --- АДАПТИВНЕ КОМПОНУВАННЯ ---
    def adaptive_ui(self):
        # Висота меню завжди дорівнює висоті вікна
        self.menu_frame.configure(
            height=self.winfo_height()
        )

        self.chat_field.place(
            x=self.menu_frame.winfo_width()
        )

        self.chat_field.configure(
            width=self.winfo_width() - self.menu_frame.winfo_width() - 20,
            height=self.winfo_height() - 40
        )

        self.send_button.place(
            x=self.winfo_width() - self.send_button.winfo_width(),
            y=self.winfo_height() - self.send_button.winfo_height()
        )
        self.bind("<Return>", lambda e: self.send_message())

        self.message_entry.place(
            x=self.menu_frame.winfo_width(),
            y=self.send_button.winfo_y()
        )

        self.message_entry.configure(
            height=self.send_button.winfo_height(),
            width=self.winfo_width() - self.send_button.winfo_width() - self.menu_frame.winfo_width()
        )

        self.open_img_button.place(x=self.winfo_width() - 105, y=self.send_button.winfo_y())

        self.after(50, self.adaptive_ui)

    # --- ЗБЕРЕЖЕННЯ ІМЕНІ
    def save_name(self):
        new_name = self.entry.get().strip()
        if new_name:
            self.username = new_name
            self.add_message(
                f"Ваш новий нік: {self.username}",
                color="green",
                anchor="n"
            )

    # --- Відображення повідомлення
    def add_message(self, message, img=None, color='grey', anchor='w'):
        message_frame = CTkFrame(
            self.chat_field,
            fg_color=color
        )
        message_frame.pack(
            pady=5,
            anchor=anchor
        )
        wrapleng_size = self.winfo_width() - self.menu_frame.winfo_width() - 40

        if not img:
            CTkLabel(
                message_frame,
                text=message,
                wraplength=wrapleng_size,
                text_color='white',
                justify='left').pack(
                padx=10,
                pady=5
            )
        else:
            CTkLabel(
              message_frame,
              text=message,
              wraplength=wrapleng_size,
              text_color='white',
              image=img,
              compound='top',
              justify='left').pack(
              padx=10,
              pady=5
            )

    # --- Надсилання повідомлення
    def send_message(self):
        message = self.message_entry.get()
        if message:
            self.add_message(
                f"{self.username}: {message}",
                color="blue",
                anchor="e"
            )
            data = f"TEXT@{self.username}@{message}\n"
            try:
                self.sock.sendall(data.encode("utf-8"))
            except:
                self.add_message(
                    "Помилка відправлення повідомлення",
                     color="red",
                     anchor="e"
                )
        self.message_entry.delete(0,"end")
    # --- Підключення для отримання повідомлення
    def recv_message(self):
        buffer = ""
        while True:
            try:
                chunk = self.sock.recv(4096)

                if not chunk:
                    break

                buffer += chunk.decode("utf-8", errors="ignore")

                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    self.handle_line(line.strip())
            except:
                pass

    # --- Підключення для відображення повідомлення
    def handle_line(self, line):
        if not line:
            return

        parts = line.split("@")
        msg_type = parts[0]

        if msg_type == "TEXT":
            if len(parts) >= 3:
                author = parts[1]
                message = parts[2]
                self.add_message(
                    f"{author}: {message}",
                    color="purple",
                    anchor="w"
                )

        elif msg_type == "IMAGE":
            if len(parts) >= 4:
                author = parts[1]
                message = parts[2]
                b64_img = parts[3]

                try:
                    img_data = base64.b64decode(b64_img)
                    pil_img = Image.open(io.BytesIO(img_data))
                    ctk_img = CTkImage(pil_img, size=(300, 300))
                    self.add_message(
                        f"{author} надіслав(ла) зображення: {message}",
                        img=ctk_img,
                        color="purple",
                        anchor='w'
                    )

                except Exception as e:
                    self.add_message(f"Помилка відображення зображення: {e}")


    # --- Підключення для відправки картинок
    def open_image(self):
        file_name = filedialog.askopenfilename()
        if not file_name:
            return
        try:
            with open(file_name, "rb") as f:
                raw = f.read()
            b64_data = base64.b64encode(raw).decode()
            short_name = os.path.basename(file_name)
            data = f"IMAGE@{self.username}@{short_name}@{b64_data}\n"
            self.sock.sendall(data.encode())
            self.add_message(
                '',
                CTkImage(light_image=Image.open(file_name),
                size=(300, 300)),
                anchor="n"
                )

        except Exception as e:
            self.add_message(f"Не вдалося надіслати зображення: {e}")


Login().mainloop()