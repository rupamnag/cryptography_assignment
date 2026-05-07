# Diffie-Hellman Key Exchange

P = 23
G = 9

print("Prime Number:", P)
print("Primitive Root:", G)

# Alice private key
alice = 4

# Bob private key
bob = 3

# Public keys
x = (G**alice) % P
y = (G**bob) % P

# Secret keys
ka = (y**alice) % P
kb = (x**bob) % P

print("\nSecret Key for Alice:", ka)
print("Secret Key for Bob:", kb)
