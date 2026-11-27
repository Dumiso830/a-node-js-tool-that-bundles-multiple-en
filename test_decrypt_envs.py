import pytest
import os
import env_encrypter
def test_decrypt_envs():
    key = env_encrypter.main.encrypt_envs()
    env_encrypter.decrypt_envs(key)
    assert os.path.exists('.env')