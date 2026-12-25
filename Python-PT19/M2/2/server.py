print("Start SERVER")

from socket import *
server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(('localhost', 12344))
server_socket.listen(1)
print("Сервер чекає клієнта")

conn, addr = server_socket.accept()
print("Клієнт підключився")
client_name = conn.recv(1024).decode()
print(f"Відбулось підключення, на сервер доєднався {client_name}")

conn.send("Вітаю на сервері LOGIKA".encode())

while True:
    ans = conn.recv(1024).decode()
    if ans.lower()=="name":
        conn.send(f"Тебе звати {client_name}".encode())
    elif ans.lower()=="exit":
        conn.send(f"Граного дня, повертайся".encode())
        break
    else:
        conn.send(f"Невідома команда".encode())

conn.close()
server_socket.close()