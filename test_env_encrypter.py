import pytest
import os
import env_encrypter
def test_encrypt_envs():
    with open('.env', 'w') as file:
        file.write('key=value
')
    env_encrypter.main.main()
    assert os.path.exists('encrypted.env')