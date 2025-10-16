from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from .. import models , scheme , passwordhash ,JWTtoken
from ..database import get_db




router = APIRouter(
    tags=["Authentication"]
)

@router.post("/login")
def login(pycaling : scheme.Login , db : Session = Depends(get_db)):
    UsEr = db.query(models.SQldataUsers).filter(models.SQldataUsers.email == pycaling.Username).first()
    if not UsEr:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    if not passwordhash.verifying(pycaling.passwd, UsEr.password ):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Incorrect password" )
    
    #Generate a jwt token and return

    access_token = JWTtoken.create_access_token( data={"sub": UsEr.email} )
    return {"access_token": access_token, "token_type":"bearer"}

    
    # return UsEr