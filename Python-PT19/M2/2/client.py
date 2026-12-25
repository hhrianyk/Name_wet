print("Client started")

name = input("Як тебе звати?")

from socket import *
client_socket = socket(AF_INET, SOCK_STREAM)
client_socket.connect(("localhost", 12344))
client_socket.send(name.encode())
print(client_socket.recv(256).decode())

while True:
    ans = input()
    client_socket.send(ans.encode())
    print(client_socket.recv(256).decode())
    if ans.lower() == "exit":
        client_socket.close()
        break



