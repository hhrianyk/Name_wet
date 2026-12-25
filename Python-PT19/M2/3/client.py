from socket import *

name = input("Як тебе зватит?")
client_socket = socket(AF_INET, SOCK_STREAM)
client_socket.connect(("localhost", 12345))

client_socket.send(name.encode())
print(client_socket.recv(1024).decode())




