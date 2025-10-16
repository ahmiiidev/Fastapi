from pwdlib import PasswordHash

passwordH = PasswordHash.recommended()

def hashed(password : str):
    return passwordH.hash(password)

def verifying(Plain_passwd , Hashed_passwd):
    return passwordH.verify(Plain_passwd , Hashed_passwd)