import socket
import threading


def receive_messages(sock):
    """Поток для получения сообщений"""
    while True:
        try:
            message = sock.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"\n{message}")
        except:
            break


def start_chat_client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('localhost', 9999))

    # Ввод никнейма
    '''while True:
        nickname = input("Введите ваш никнейм: ")
        sock.send(nickname.encode('utf-8'))
        answer = sock.recv(1024).decode('utf-8')
        if answer == 'error':
            print(f"Никнейм {nickname} уже используется, введите другой")
        else:
            break'''
    nickname = input("Введите ваш никнейм: ")
    sock.send(nickname.encode('utf-8'))

    try:

        print("Введите сообщение (exit для выхода):")

        # Запускаем поток для получения сообщений
        receiver = threading.Thread(target=receive_messages, args=(sock,))
        receiver.daemon = True
        receiver.start()

        # Основной цикл отправки сообщений
        while True:
            message = input()
            if message.lower() == 'exit':
                sock.send(message.encode('utf-8'))
                break
            sock.send(message.encode('utf-8'))

    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        sock.close()
        print("Выход из чата")


if __name__ == "__main__":
    start_chat_client()