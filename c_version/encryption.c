#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "encryption.h"

void xor_encrypt(char *msg, const char *key) {
    int key_len = strlen(key);
    for (int i = 0; msg[i] != '\0'; i++) {
        msg[i] ^= key[i % key_len];
    }
}

void xor_decrypt(char *msg, const char *key) {
    xor_encrypt(msg, key); // XOR is symmetric
}

// For simplicity, RSA parts can be simulated using placeholder logic
// (or you can use OpenSSL libraries if allowed)
