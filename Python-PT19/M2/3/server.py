from socket import *

server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(('localhost', 12345))
server_socket.listen(20)

print("Чекаю на клієнта")

conn, addr = server_socket.accept()
print("Новий клієнт:", addr)

name = conn.recv(1024).decode()
conn.send("Вітаю на нашому красивому сервері".encode())
print("Новий користувач:", name)