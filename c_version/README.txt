Project: Encrypted Client-Server Communication (C Version)

Overview:
This project implements a simple TCP-based client-server communication system in C. 
Messages exchanged between the client and server are encrypted using a custom XOR symmetric encryption algorithm. 
The system is modular and ready to be extended for other encryption schemes like RSA.

Protocol Used:
- TCP (Transmission Control Protocol)
  - Provides reliable, ordered, and error-checked delivery of data between client and server.
- Default Port: 8080 (can be modified in client.c and server.c).

How the Program Works:

Server:
1. Starts and listens for incoming client connections on port 8080.
2. Accepts a client connection.
3. Receives the encrypted message from the client.
4. Decrypts the message using the XOR algorithm.
5. Prints both the encrypted and decrypted messages.
6. Sends back an acknowledgment ("Message received!") to the client after encrypting it.

Client:
1. Connects to the server on localhost (127.0.0.1) at port 8080.
2. Reads a message from the user.
3. Encrypts the message using XOR.
4. Sends the encrypted message to the server.
5. Receives the encrypted acknowledgment from the server.
6. Decrypts it and prints it.

Folder Structure:
C_version/
│
├── client.c       → Client-side logic: connects to server, sends encrypted messages, receives responses.
├── server.c       → Server-side logic: listens for clients, decrypts messages, sends encrypted acknowledgments.
├── encryption.c   → Implements XOR encryption/decryption functions (and placeholders for RSA).
├── encryption.h   → Header file declaring encryption functions and the key (KEY).
├── client         → Compiled client executable.
├── server         → Compiled server executable.
├── redo.txt       → Instructions for running the project (this file).
├── README.txt     → Optional original README file (can be empty or customized).

Compilation Instructions:

1. Open a terminal and navigate to the C_version folder:
   cd "/Users/premrathod/Documents/CNS AAT-1/C_version"

2. Compile the server:
   gcc server.c encryption.c -o server

3. Compile the client:
   gcc client.c encryption.c -o client

Note: If you get a permission error while running executables:
   chmod +x server client

Running the Program:

1. Start the server in one terminal:
   ./server

   Output:
   Server listening on port 8080...

2. Start the client in a separate terminal:
   ./client

3. Input a message when prompted, e.g., "Hello Server".

   Output on server:
   Encrypted message received: <some gibberish>
   Decrypted message: Hello Server

   Output on client:
   Server: Message received!

4. You can open additional terminals and run ./client to simulate multiple clients.

Encryption Details:

Symmetric XOR Encryption:
- Implemented in encryption.c.
- Key defined in encryption.h as:
  #define KEY "mykey123"
- XOR properties:
  - Encryption and decryption are the same operation.
  - Simple and lightweight for demonstration purposes.

RSA (Asymmetric):
- Placeholder functions exist in encryption.c/encryption.h.
- Not yet fully implemented in this version.

Notes / Tips:
- This system runs locally (localhost); for network use, update the IP in client.c.
- Designed for educational purposes: demonstrates client-server communication and custom encryption.
- Modular code: encryption functions are separate from networking logic.
- Can be extended to handle multiple clients concurrently using fork() or threads.

