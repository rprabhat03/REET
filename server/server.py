import socket

HOST = "127.0.0.1"
PORT = 9001

server = socket.socket()

server.bind((HOST, PORT))

server.listen(5)

print("Server running on port", PORT)

while True:

    client, addr = server.accept()

    print("Middlebox connected:", addr)

    file = open("received_file.txt", "ab")

    while True:

        data = client.recv(8192)

        if not data:
            break

        file.write(data)

        print("Packet received:", len(data))

    file.close()