# encryption.py

KEY = "mykey123"

# XOR symmetric encryption/decryption
def xor_encrypt(msg, key=KEY):
    return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(msg))

def xor_decrypt(msg, key=KEY):
    # XOR is symmetric, same as encryption
    return xor_encrypt(msg, key)

# Optional RSA part (requires `rsa` library)
try:
    import rsa

    def generate_keys():
        return rsa.newkeys(512)

    def rsa_encrypt(msg, pubkey):
        return rsa.encrypt(msg.encode(), pubkey)

    def rsa_decrypt(cipher, privkey):
        return rsa.decrypt(cipher, privkey).decode()

except ImportError:
    # If rsa library is not installed, just provide placeholder functions
    def generate_keys():
        return None, None

    def rsa_encrypt(msg, pubkey):
        return msg

    def rsa_decrypt(cipher, privkey):
        return cipher
