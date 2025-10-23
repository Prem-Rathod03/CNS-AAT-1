#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>
#include "encryption.h"

#define PORT 8080
#define BUFFER 1024

int main() {
    int sockfd, new_sock;
    struct sockaddr_in serverAddr, clientAddr;
    char buffer[BUFFER];
    socklen_t addr_size;

    sockfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sockfd < 0) {
        printf("Error creating socket\n");
        exit(1);
    }

    serverAddr.sin_family = AF_INET;
    serverAddr.sin_port = htons(PORT);
    serverAddr.sin_addr.s_addr = INADDR_ANY;

    bind(sockfd, (struct sockaddr*)&serverAddr, sizeof(serverAddr));
    listen(sockfd, 5);
    printf("Server listening on port %d...\n", PORT);

    addr_size = sizeof(clientAddr);
    new_sock = accept(sockfd, (struct sockaddr*)&clientAddr, &addr_size);
    recv(new_sock, buffer, BUFFER, 0);
    printf("Encrypted message received: %s\n", buffer);

    xor_decrypt(buffer, KEY);
    printf("Decrypted message: %s\n", buffer);

    strcpy(buffer, "Message received!");
    xor_encrypt(buffer, KEY);
    send(new_sock, buffer, strlen(buffer), 0);

    close(new_sock);
    close(sockfd);
    return 0;
}
