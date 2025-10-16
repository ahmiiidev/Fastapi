from pydantic import BaseModel , EmailStr
from typing import Optional,List

class pydata(BaseModel):

    title : str
    body : str

class pydatabase(pydata):
    class Config:
        from_atributes = True
class pydataupdate(BaseModel):

    title : Optional[str] = None
    body : Optional[str] = None



class pyUsers(BaseModel):

    name : str
    email : EmailStr
    password : str

class ShowUser(BaseModel):

    name : str
    email : EmailStr
    BlogUse : List[pydata]

    class Config:
        from_attributes=True


class showblog(BaseModel):

    title : str
    body : str
    UsersUse : ShowUser
    class Config:
        from_attributes = True   

class Login(BaseModel):
    Username: str
    passwd: str  

class Token(BaseModel):
    access_token : str
    token_type : str

class Tokendata(BaseModel):
    hash_passwd : Optional[str] = None