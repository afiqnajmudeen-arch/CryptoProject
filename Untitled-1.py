def caesar_encrypt(plaintext, key):
    result = ""

    for char in plaintext:
        if char.isalpha():
            shift = key % 26
            if char.islower():
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            else:
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            result += char

    return result


def caesar_decrypt(ciphertext, key):
    return caesar_encrypt(ciphertext, -key)


text = input("Enter text: ")
key = int(input("Enter key: "))

encrypted = caesar_encrypt(text, key)
print("Encrypted:", encrypted)

decrypted = caesar_decrypt(encrypted, key)
print("Decrypted:", decrypted)