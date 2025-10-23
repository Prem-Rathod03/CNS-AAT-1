#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>
#include "encryption.h"

#define PORT 8080
#define BUFFER 1024

int main() {
    int sock;
    struct sockaddr_in serverAddr;
    char buffer[BUFFER];

    sock = socket(AF_INET, SOCK_STREAM, 0);
    serverAddr.sin_family = AF_INET;
    serverAddr.sin_port = htons(PORT);
    serverAddr.sin_addr.s_addr = inet_addr("127.0.0.1");

    connect(sock, (struct sockaddr*)&serverAddr, sizeof(serverAddr));

    printf("Enter message: ");
    fgets(buffer, BUFFER, stdin);
    buffer[strcspn(buffer, "\n")] = 0;

    xor_encrypt(buffer, KEY);
    send(sock, buffer, strlen(buffer), 0);

    recv(sock, buffer, BUFFER, 0);
    xor_decrypt(buffer, KEY);
    printf("Server: %s\n", buffer);

    close(sock);
    return 0;
}
