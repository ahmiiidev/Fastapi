from pydantic import BaseModel , EmailStr
from typing import Optional

#---------------------------------------------------------------------------
#                           Pydantic of data define
#---------------------------------------------------------------------------

class pydata(BaseModel):

    name : str
    email : EmailStr
    passwd : str

class pydataupdate(BaseModel):
    
    name : Optional[str] = None
    email : Optional[EmailStr] = None
    passwd : Optional[str] = None

