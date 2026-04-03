def generate_keystream(text, key):
    keystream = ""
    key_index = 0

    for i in range(len(text)):
        keystream += key[key_index]
        key_index = (key_index + 1) % len(key)

    return keystream


def xor_encrypt(plaintext, key):
    keystream = generate_keystream(plaintext, key)
    ciphertext = []

    for p, k in zip(plaintext, keystream):
        cipher_char = chr(ord(p) ^ ord(k))
        ciphertext.append(cipher_char)

    return ''.join(ciphertext), keystream


def xor_decrypt(ciphertext, key):
    keystream = generate_keystream(ciphertext, key)
    plaintext = []

    for c, k in zip(ciphertext, keystream):
        plain_char = chr(ord(c) ^ ord(k))
        plaintext.append(plain_char)

    return ''.join(plaintext), keystream


def to_binary(text):
    return ' '.join(format(ord(char), '08b') for char in text)


plaintext = input("Enter plaintext: ")
key = input("Enter key: ")

encrypted, enc_keystream = xor_encrypt(plaintext, key)
print("Keystream:", enc_keystream)
print("Encrypted (binary):", to_binary(encrypted))

decrypted, dec_keystream = xor_decrypt(encrypted, key)
print("Decrypted:", decrypted)