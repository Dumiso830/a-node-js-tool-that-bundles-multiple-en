from env_encrypter import encrypt_envs, decrypt_envs
if __name__ == '__main__':
    key = encrypt_envs()
    print(key)