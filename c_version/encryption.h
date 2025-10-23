#ifndef ENCRYPTION_H
#define ENCRYPTION_H

#define KEY "mykey123"

// Symmetric XOR encryption
void xor_encrypt(char *msg, const char *key);
void xor_decrypt(char *msg, const char *key);

// RSA functions
void generate_rsa_keys();
char* rsa_encrypt(const char *msg, const char *pubkey);
char* rsa_decrypt(const char *msg, const char *privkey);

#endif
