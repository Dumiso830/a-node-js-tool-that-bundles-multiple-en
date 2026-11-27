import os; import cryptography.fernet; import dotenv; def decrypt_envs(key):
    with open('encrypted.env', 'rb') as file:
        encrypted = file.read()
    cipher = fernet.Fernet(key)
    decrypted = cipher.decrypt(encrypted).decode()
    with open('.env', 'w') as file:
        file.write(decrypted)
