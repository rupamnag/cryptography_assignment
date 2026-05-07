# Digital Signature Generation and Verification

import hashlib

# Sender Side
message = input("Enter message: ")

hash_value = hashlib.sha256(message.encode()).hexdigest()

print("\nGenerated Digital Signature:", hash_value)

# Receiver Side
received_message = input("\nEnter received message for verification: ")

received_hash = hashlib.sha256(received_message.encode()).hexdigest()

print("Received Digital Signature:", received_hash)

# Verification
if hash_value == received_hash:
    print("\nSignature Verified Successfully")
else:
    print("\nSignature Verification Failed")
