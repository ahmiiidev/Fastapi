from fastapi import status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from .. import models , scheme , passwordhash
from ..database import get_db



def created(pycaluser : scheme.pyUsers , db : Session):
    pos = db.query(models.SQldataUsers).filter(models.SQldataUsers.email == pycaluser.email).first()

    if pos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    pycaluser.password = passwordhash.hashed(pycaluser.password)
    user_pos = models.SQldataUsers(**pycaluser.dict())
    db.add(user_pos)
    db.commit()
    db.refresh(user_pos)
    return user_pos






def seeing(id : int,db : Session):
    getu = db.query(models.SQldataUsers).filter(models.SQldataUsers.id == id).first()

    if not getu:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    return getu