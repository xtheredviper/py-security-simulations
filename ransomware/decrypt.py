from cryptography.fernet import Fernet
import os

with open("key.key", "rb") as key_file:
    key = key_file.read()

fernet = Fernet(key)

folder = "../test_files"

for filename in os.listdir(folder):
    file_path = os.path.join(folder, filename)

    with open(file_path, "rb") as file:
        data = file.read()

    decrypted = fernet.decrypt(data)

    with open(file_path, "wb") as file:
        file.write(decrypted)

print("Files successfully decrypted!")
