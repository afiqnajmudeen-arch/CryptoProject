def xor_strings(a, b):
    result = ""
    for x, y in zip(a, b):
        result += str(int(x) ^ int(y))
    return result


def text_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)


def binary_to_text(binary):
    chars = []
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        chars.append(chr(int(byte, 2)))
    return ''.join(chars)


def generate_round_keys(key, rounds=8):
    binary_key = text_to_binary(key)

    while len(binary_key) < rounds * 8:
        binary_key += binary_key

    round_keys = []
    for i in range(rounds):
        round_key = binary_key[i:i+8]
        round_keys.append(round_key)

    return round_keys


def round_function(right, round_key):
    expanded_key = round_key
    while len(expanded_key) < len(right):
        expanded_key += round_key
    expanded_key = expanded_key[:len(right)]

    return xor_strings(right, expanded_key)


def feistel_encrypt(plaintext, key, rounds=8):
    binary_plaintext = text_to_binary(plaintext)

    while len(binary_plaintext) % 16 != 0:
        binary_plaintext += '0'

    round_keys = generate_round_keys(key, rounds)
    ciphertext = ""

    for i in range(0, len(binary_plaintext), 16):
        block = binary_plaintext[i:i+16]
        left = block[:8]
        right = block[8:]

        for r in range(rounds):
            new_left = right
            f_result = round_function(right, round_keys[r])
            new_right = xor_strings(left, f_result)

            left = new_left
            right = new_right

        ciphertext += left + right

    return ciphertext, round_keys

def feistel_decrypt(ciphertext, key, rounds=8):
    round_keys = generate_round_keys(key, rounds)
    round_keys.reverse()

    decrypted_binary = ""

    for i in range(0, len(ciphertext), 16):
        block = ciphertext[i:i+16]
        left = block[:8]
        right = block[8:]

        for r in range(rounds):
            new_right = left
            f_result = round_function(left, round_keys[r])
            new_left = xor_strings(right, f_result)

            left = new_left
            right = new_right

        decrypted_binary += left + right

    return binary_to_text(decrypted_binary).rstrip('\x00')


plaintext = input("Enter plaintext: ")
key = input("Enter key: ")

encrypted, round_keys = feistel_encrypt(plaintext, key)
print("Round keys:", round_keys)
print("Encrypted (binary):", encrypted)
decrypted = feistel_decrypt(encrypted, key)
print("Decrypted:", decrypted)