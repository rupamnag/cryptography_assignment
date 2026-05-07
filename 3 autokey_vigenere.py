# Auto-Key Vigenere Cipher


def encrypt(plain, key):
    key = key + plain
    cipher = ""

    for i in range(len(plain)):
        p = ord(plain[i]) - ord("A")
        k = ord(key[i]) - ord("A")

        c = (p + k) % 26
        cipher += chr(c + ord("A"))

    return cipher


def decrypt(cipher, key):
    plain = ""

    for i in range(len(cipher)):
        k = ord(key[i]) - ord("A")
        c = ord(cipher[i]) - ord("A")

        p = (c - k + 26) % 26
        ch = chr(p + ord("A"))

        plain += ch
        key += ch

    return plain


plain = input("Enter plaintext (uppercase): ")
key = input("Enter key (uppercase): ")

cipher = encrypt(plain, key)

print("\nEncrypted Text:", cipher)

text = decrypt(cipher, key)

print("Decrypted Text:", text)
