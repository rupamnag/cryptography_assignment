# Vigenere Cipher Program


def generate_key(text, key):
    key = list(key)

    if len(text) == len(key):
        return "".join(key)

    for i in range(len(text) - len(key)):
        key.append(key[i % len(key)])

    return "".join(key)


def encrypt(text, key):
    cipher = ""

    for i in range(len(text)):
        x = (ord(text[i]) + ord(key[i])) % 26
        x += ord("A")
        cipher += chr(x)

    return cipher


def decrypt(cipher, key):
    plain = ""

    for i in range(len(cipher)):
        x = (ord(cipher[i]) - ord(key[i]) + 26) % 26
        x += ord("A")
        plain += chr(x)

    return plain


text = input("Enter plaintext (uppercase): ")
key = input("Enter keyword (uppercase): ")

new_key = generate_key(text, key)

cipher = encrypt(text, new_key)

print("\nEncrypted Text:", cipher)

plain = decrypt(cipher, new_key)

print("Decrypted Text:", plain)
