from datetime import datetime , timedelta
from typing import Optional
import jwt



SECRET_KEY = "195d3010af8b2ea26ac7a5c03f866ada0d457b278bb5be30f585408e519da975"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# def create_access_token(data : dict , expire_token : Optional[timedelta] = None):
#     to_encoded = data.copy()

#     if expire_token:
#         expire = datetime.now + expire_token
#     else:
#         expire = datetime.now + timedelta(minutes=15)
#     to_encoded.update({"exp":expire})
#     encoded_jwt = jwt.encode(to_encoded , SECRET_KEY , algorithm=ALGORITHM)
#     return encoded_jwt

def create_access_token(data : dict ):
    to_encoded = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encoded.update({"exp":expire})

    encoded_jwt = jwt.encode(to_encoded , SECRET_KEY , algorithm=ALGORITHM)
    return encoded_jwt