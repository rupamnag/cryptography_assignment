# Simplified DES using XOR logic


def xor(a, b):
    result = ""

    for i in range(len(a)):
        if a[i] == b[i]:
            result += "0"
        else:
            result += "1"

    return result


plain = input("Enter binary plaintext: ")
key = input("Enter binary key: ")

cipher = xor(plain, key)

print("\nEncrypted Binary:", cipher)

original = xor(cipher, key)

print("Decrypted Binary:", original)
