import math

def columnar_encrypt(plaintext, key):
    plaintext = plaintext.replace(" ", "")
    num_columns = key
    num_rows = math.ceil(len(plaintext) / num_columns)

    grid = [['' for _ in range(num_columns)] for _ in range(num_rows)]

    index = 0
    for row in range(num_rows):
        for col in range(num_columns):
            if index < len(plaintext):
                grid[row][col] = plaintext[index]
                index += 1

    ciphertext = ""
    for col in range(num_columns):
        for row in range(num_rows):
            if grid[row][col] != '':
                ciphertext += grid[row][col]

    return ciphertext


def columnar_decrypt(ciphertext, key):
    num_columns = key
    num_rows = math.ceil(len(ciphertext) / num_columns)
    num_shaded_boxes = (num_columns * num_rows) - len(ciphertext)

    grid = [['' for _ in range(num_columns)] for _ in range(num_rows)]

    index = 0
    for col in range(num_columns):
        for row in range(num_rows):
            if row == num_rows - 1 and col >= num_columns - num_shaded_boxes:
                continue
            if index < len(ciphertext):
                grid[row][col] = ciphertext[index]
                index += 1

    plaintext = ""
    for row in range(num_rows):
        for col in range(num_columns):
            if grid[row][col] != '':
                plaintext += grid[row][col]

    return plaintext


text = input("Enter text: ")
key = int(input("Enter number of columns (key): "))

encrypted = columnar_encrypt(text, key)
print("Encrypted:", encrypted)

decrypted = columnar_decrypt(encrypted, key)
print("Decrypted:", decrypted)