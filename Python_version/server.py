import socket
from encryption import xor_encrypt, xor_decrypt, generate_keys, rsa_encrypt, rsa_decrypt

HOST = '127.0.0.1'
PORT = 8080

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)
print(f"Server listening on {HOST}:{PORT}...")

# Accept client connection
conn, addr = server.accept()
print("Connected by:", addr)

# Ask client which encryption mode is used
mode = conn.recv(1024).decode().strip()

if mode == '1':
    # Symmetric XOR mode
    key = "mykey123"
    data = conn.recv(1024).decode()
    dec_msg = xor_decrypt(data, key)
    print("Decrypted message (XOR):", dec_msg)

    # Send acknowledgment
    reply = xor_encrypt("Message received!", key)
    conn.send(reply.encode())

elif mode == '2':
    # Asymmetric RSA mode
    pubkey, privkey = generate_keys()

    # Send public key to client
    if pubkey is not None:
        conn.send(pubkey.save_pkcs1())

        # Receive encrypted message
        data = conn.recv(1024)
        dec_msg = rsa_decrypt(data, privkey)
        print("Decrypted message (RSA):", dec_msg)

        # Send acknowledgment
        enc_ack = rsa_encrypt("Message received!", pubkey)
        conn.send(enc_ack)
    else:
        print("RSA not available. Please install the 'rsa' library.")
        conn.send(b"RSA not supported on this system.")

else:
    print("Invalid mode received from client.")
    conn.send(b"Invalid mode selected.")

# Close connection
conn.close()
server.close()
print("Server closed.")
