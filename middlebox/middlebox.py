import socket
from middlebox.stats import update_stats

cache = set()

HOST = "0.0.0.0"
PORT = 9000

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 9001

server_socket = socket.socket()
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print("Middlebox running on port", PORT)

while True:

    client, addr = server_socket.accept()

    print("Client connected:", addr)

    server_conn = socket.socket()
    server_conn.connect((SERVER_HOST, SERVER_PORT))

    while True:

        data = client.recv(8192)

        if not data:
            break

        fingerprint, encrypted = data.split(b"||", 1)

        size = len(encrypted)

        if fingerprint in cache:

            print("Duplicate packet detected:", fingerprint[:10])

            update_stats(size, False)

        else:

            cache.add(fingerprint)

            print("Forwarding new packet:", fingerprint[:10])

            update_stats(size, True)

            server_conn.send(encrypted)

    server_conn.close()