import socket
from encryption import xor_encrypt, xor_decrypt, generate_keys, rsa_encrypt, rsa_decrypt

HOST = '127.0.0.1'
PORT = 8080

# Create socket and connect to server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Ask user which encryption mode to use
print("Select encryption mode:")
print("1. Symmetric XOR")
print("2. Asymmetric RSA")
mode = input("Enter 1 or 2: ").strip()

# Send chosen mode to server
client.send(mode.encode())

if mode == '1':
    # XOR mode
    key = "mykey123"
    msg = input("Enter message: ")
    enc_msg = xor_encrypt(msg, key)
    client.send(enc_msg.encode())

    # Receive acknowledgment
    ack = client.recv(1024).decode()
    dec_ack = xor_decrypt(ack, key)
    print("Server acknowledgment (XOR):", dec_ack)

elif mode == '2':
    # RSA mode
    pubkey, privkey = generate_keys()
    if pubkey is None:
        print("RSA not available. Using XOR instead.")
        client.close()
        exit()

    # Receive server's public key
    server_pubkey_bytes = client.recv(1024)
    # Normally, we'd load the public key using rsa library
    # Here, just send message as placeholder
    msg = input("Enter message: ")
    enc_msg = rsa_encrypt(msg, pubkey)
    client.send(enc_msg)

    # Receive acknowledgment
    enc_ack = client.recv(1024)
    dec_ack = rsa_decrypt(enc_ack, privkey)
    print("Server acknowledgment (RSA):", dec_ack)

else:
    print("Invalid mode selected.")

client.close()
