import socket
import threading

clients = []

def distribution(message, sender, nickname):
    for client in clients[:]:
        if client != sender:
            client.send(f"{nickname}: {message}".encode('utf-8'))

def welcome(nickname):
    for client in clients[:]:
        client.send(f"Welcome {nickname}".encode('utf-8'))

def goodbye(sender, nickname):
    for client in clients[:]:
        if client != sender:
            client.send(f"{nickname} покинул чат".encode('utf-8'))

def delet(sender):
    for client in clients:
        if client == sender:
            clients.remove(client)

'''def check(nickname):
    for client in clients[:]:
        if client == nickname:
            ans = 'error'
            return ans
    ans = 'ok'
    return ans'''

def handle_client(client, addr):
    print('Connected:', addr)

    '''while True:
        nickname_data = client.recv(1024)
        nickname = nickname_data.decode()
        ans = check(nickname)
        if ans == 'ok':
            break
        else:
            print(ans)
            client.send(ans.encode('utf-8'))'''
    nickname_data = client.recv(1024)
    nickname = nickname_data.decode()
    clients.append(client)
    print(f"Client {addr} nickname: {nickname}")

    welcome(nickname)
    #client.send(f"Welcome {nickname}".encode('utf-8'))

    while True:
        message_data = client.recv(1024)
        if not message_data:
            break
        message = message_data.decode('utf-8')
        print(message)
        if message == 'exit':
            goodbye(client, nickname)
            delet(client)
        else:
            distribution(message, client, nickname)
        #print(f"Client {nickname} message: {message}")
    client.close()
    print('Disconnected:', addr)

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('localhost', 9999))  # исправлено
sock.listen(5)

while True:
    client, addr = sock.accept()
    # Запускаем обработку клиента в отдельном потоке
    threading.Thread(target=handle_client, args=(client, addr)).start()