from pwdlib import PasswordHash

passwordH = PasswordHash.recommended()

def hashed(password : str):
    return passwordH.hash(password)

