# Transposition Cipher

import math


def encrypt(message, key):
    cipher = [""] * key

    for col in range(key):
        pointer = col

        while pointer < len(message):
            cipher[col] += message[pointer]
            pointer += key

    return "".join(cipher)


def decrypt(cipher, key):
    num_cols = math.ceil(len(cipher) / key)
    num_rows = key
    num_shaded = (num_cols * num_rows) - len(cipher)

    plain = [""] * num_cols

    col = 0
    row = 0

    for symbol in cipher:
        plain[col] += symbol
        col += 1

        if (col == num_cols) or (col == num_cols - 1 and row >= num_rows - num_shaded):
            col = 0
            row += 1

    return "".join(plain)


message = input("Enter message: ")
key = int(input("Enter key: "))

cipher = encrypt(message, key)

print("\nEncrypted Message:", cipher)

plain = decrypt(cipher, key)

print("Decrypted Message:", plain)
