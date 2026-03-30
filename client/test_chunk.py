from utils.chunker import chunk_file
from utils.hashing import get_hash
from utils.encryption import encrypt

file = "bigfile.txt"

for i, chunk in enumerate(chunk_file(file)):

    fingerprint = get_hash(chunk)

    encrypted = encrypt(chunk)

    print("Chunk", i+1)
    print("Original Size:", len(chunk))
    print("Encrypted Size:", len(encrypted))
    print("Hash:", fingerprint)
    print()