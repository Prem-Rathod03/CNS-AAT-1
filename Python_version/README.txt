# README.txt – Python Version (Client-Server Encrypted Messaging)

Project Name: Client-Server Encrypted Messaging System (Python)

Description:
This project demonstrates a simple client-server communication system in Python using TCP sockets.
Messages sent between the client and server are encrypted, supporting two modes:

1. Symmetric encryption (XOR)
2. Asymmetric encryption (RSA)

The system allows the client to send a message to the server, the server decrypts it, prints it, 
and responds with an acknowledgment message, which is also encrypted.

--------------------------------------------------
Files and Their Roles:

1. client.py
   - Acts as the client in the TCP client-server model.
   - Prompts the user to select the encryption mode (XOR or RSA).
   - Encrypts the message and sends it to the server.
   - Receives and decrypts the server acknowledgment.

2. server.py
   - Acts as the server in the TCP client-server model.
   - Listens for incoming client connections.
   - Receives encrypted messages, decrypts, prints them.
   - Sends back an acknowledgment message in the same encryption mode.

3. encryption.py
   - Contains all encryption-related functions.
   - xor_encrypt(msg, key) and xor_decrypt(msg, key) handle symmetric XOR encryption.
   - generate_keys(), rsa_encrypt(msg, pubkey), and rsa_decrypt(cipher, privkey) handle RSA asymmetric encryption.

--------------------------------------------------
Protocol Used:

- TCP (Transmission Control Protocol)
  - Reliable, connection-oriented protocol.
  - Ensures messages are delivered in order without loss.

- Encryption Protocols Supported:
  - XOR (Symmetric key, same key used for encrypt/decrypt)
  - RSA (Asymmetric key, public key encrypts, private key decrypts)

--------------------------------------------------
How It Works:

1. The server is started first and listens on a predefined port (default 8080).
2. The client connects to the server’s IP and port.
3. Client selects encryption mode and sends it to the server.
4. Client encrypts the message and sends it.
5. Server receives, decrypts, prints the message, encrypts acknowledgment, and sends it back.
6. Client receives acknowledgment and decrypts it.

--------------------------------------------------
Dependencies:

- Python 3.x
- Optional (for RSA): rsa library
  - Install using: pip install rsa
- XOR mode does not require any external library.

--------------------------------------------------
How to Run:

1. Open two separate terminals.
2. Navigate to the Python version folder:
   cd /path/to/Python_version
3. In the first terminal, start the server:
   python3 server.py
4. In the second terminal, start the client:
   python3 client.py
5. Follow prompts in the client to select encryption mode and send a message.

--------------------------------------------------
Example Usage:

Client Terminal:
Select encryption mode:
1. Symmetric XOR
2. Asymmetric RSA
Enter 1 or 2: 1
Enter message: Hello Server!
Server acknowledgment (XOR): Message received!

Server Terminal:
Server listening on 127.0.0.1:8080...
Connected by: ('127.0.0.1', 54321)
Decrypted message (XOR): Hello Server!

--------------------------------------------------
Notes:

- XOR encryption is simple and works without additional libraries.
- RSA encryption requires the rsa library. If it is not installed, XOR will work by default.
- Currently, the server handles one client at a time.
- For multiple messages from the same client, keep the connection alive using a loop.

