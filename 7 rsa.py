# RSA Algorithm

p = 3
q = 11

n = p * q
phi = (p - 1) * (q - 1)

e = 7


for i in range(1, phi):
    if (e * i) % phi == 1:
        d = i
        break

msg = int(input("Enter message number: "))

cipher = (msg**e) % n

print("\nEncrypted Message:", cipher)

plain = (cipher**d) % n

print("Decrypted Message:", plain)
