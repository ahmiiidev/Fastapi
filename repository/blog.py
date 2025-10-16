from fastapi import status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from .. import models , scheme 
from ..database import get_db

#This is to see blog all data

def get_all(db : Session):
    return db.query(models.SQlalchemy).all()




def created(pycal : scheme.pydata, db : Session):
    pos = db.query(models.SQlalchemy).filter(models.SQlalchemy.title == pycal.title and models.SQlalchemy.body == pycal.body).first()
    if pos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")

    newpos = models.SQlalchemy(**pycal.dict(),user_id=1)
    db.add(newpos)
    db.commit()
    db.refresh(newpos)
    return newpos



def updataed(id : int,pycl :  scheme.pydataupdate ,db : Session):
    putdata = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id).first()

    if not putdata:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    

    for keys,values in pycl.dict(exclude_none=True).items():
        setattr(putdata , keys , values)
    db.commit()
    db.refresh(putdata)
    return putdata


def Delet(id , db : Session):
    dele = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id)

    if dele.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    dele.delete()
    db.commit(dele)

    return {"detail":"Delete the data"}


def seen(id , db : Session):
    noted = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id).first()

    if not noted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    return noted
