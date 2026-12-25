
import socket
import threading
from datetime import datetime

HOST = '0.0.0.0'
PORT = 8080

clients = []
clients_lock = threading.Lock()


# Виведення повідомлень у консоль
def log(message):
    current_time = datetime.now().astimezone().strftime('%d.%m.%Y %H:%M:%S')
    print(f'[{current_time}] {message}', flush=True)


# Відправлення повідомлення всім клієнтам
def broadcast(data, exclude_socket=None):
    disconnected = []

    with clients_lock:
        for client in clients:
            if client != exclude_socket:
                try:
                    client.sendall(data)
                except (OSError, ConnectionError):
                    disconnected.append(client)

        for client in disconnected:
            if client in clients:
                clients.remove(client)
                try:
                    client.close()
                except OSError:
                    pass


# Журналювання отриманих повідомлень
def log_message(line):
    if not line:
        return

    parts = line.split('@', 3)

    msg_type = parts[0]

    if msg_type == 'TEXT' and len(parts) >= 3:
        author = parts[1]
        message = parts[2]

        log(f'💬 {author}: {message}')

    elif msg_type == 'IMAGE' and len(parts) >= 4:
        author = parts[1]
        filename = parts[2]

        log(f'🖼️ {author} надіслав(ла) зображення: {filename}')

    else:
        log(f'📨 Повідомлення: {line}')


# Обробка підключеного клієнта
def handle_client(client_socket):
    buffer = ''

    try:
        while True:
            data = client_socket.recv(4096)

            if not data:
                break

            # Декодуємо отримані дані для журналу
            buffer += data.decode('utf-8', errors='replace')

            # Відправляємо дані іншим клієнтам
            broadcast(data, exclude_socket=client_socket)

            # Обробляємо повні повідомлення
            while '\n' in buffer:
                line, buffer = buffer.split('\n', 1)
                log_message(line.strip())

    except (OSError, ConnectionError) as e:
        log(f'Помилка з клієнтом: {e}')

    finally:
        with clients_lock:
            if client_socket in clients:
                clients.remove(client_socket)

        try:
            client_socket.close()
        except OSError:
            pass

        log('🔴 Клієнт відключився')


# Запуск сервера
def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server_socket.bind((HOST, PORT))
    server_socket.listen(20)

    log(f'🟢 Сервер запущено на {HOST}:{PORT}')

    try:
        while True:
            client_socket, addr = server_socket.accept()

            with clients_lock:
                clients.append(client_socket)

            log(f'🟢 Підключився клієнт: {addr[0]}:{addr[1]}')

            t = threading.Thread(
                target=handle_client,
                args=(client_socket,),
                daemon=True
            )

            t.start()

    except KeyboardInterrupt:
        log('🟡 Завершення роботи сервера...')

    finally:
        with clients_lock:
            for client in clients:
                try:
                    client.close()
                except OSError:
                    pass

            clients.clear()

        server_socket.close()
        log('🔴 Сервер зупинено')


if __name__ == "__main__":
    main()
