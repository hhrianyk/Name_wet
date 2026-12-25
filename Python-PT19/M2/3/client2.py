from socket import *
import threading
def send_message():
    while True:
        messege = input()
        if messege.lower() == "exit":
            clientSocket.close()
            break
        clientSocket.send(messege.encode())

clientSocket = socket(AF_INET, SOCK_STREAM)

name = input("Як тебе звати?")
clientSocket.connect(("localhost", 12345))
clientSocket.send(name.encode())

print("Відповідь від сервера:", clientSocket.recv(1024).decode())

threading.Thread(target= send_message).start()
while True:
    try:
        message = clientSocket.recv(1024).decode()
        if message:
            print(message)
    except:
        break