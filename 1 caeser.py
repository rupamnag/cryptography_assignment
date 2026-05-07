# Caesar Cipher Program


def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


text = input("Enter plaintext: ")
shift = int(input("Enter shift value: "))

cipher = encrypt(text, shift)

print("\nEncrypted Text:", cipher)

plain = decrypt(cipher, shift)

print("Decrypted Text:", plain)
