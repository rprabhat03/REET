import socket

from utils.chunker import chunk_file
from utils.hashing import get_hash
from utils.encryption import encrypt

HOST = "127.0.0.1"
PORT = 9000

def start_client(file):

    s = socket.socket()

    s.connect((HOST, PORT))

    print("Connected to middlebox")

    for chunk in chunk_file(file):

        fingerprint = get_hash(chunk)

        encrypted = encrypt(chunk)

        packet = fingerprint.encode() + b"||" + encrypted

        s.send(packet)

        print("Sent chunk:", fingerprint[:10])

    s.close()

file = "bigfile.txt"

start_client(file)