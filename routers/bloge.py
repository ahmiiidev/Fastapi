from fastapi import status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from .. import models , scheme 
from ..database import get_db


router = APIRouter(
    prefix="/Blog",
    tags=["Blog"]
)



@router.post("/" , status_code=status.HTTP_201_CREATED)
def posted(pycal : scheme.pydata , db : Session = Depends(get_db)):
    pos = db.query(models.SQlalchemy).filter(models.SQlalchemy.title == pycal.title and models.SQlalchemy.body == pycal.body).first()

    if pos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")

    newpos = models.SQlalchemy(**pycal.dict(),user_id=1)
    db.add(newpos)
    db.commit()
    db.refresh(newpos)
    return newpos




@router.get("/",response_model=list[scheme.showblog])
def gett(db : Session = Depends(get_db)):
    return db.query(models.SQlalchemy).all()
    


@router.get("/{id}" ,response_model=scheme.showblog)
def getting(id : int,db : Session = Depends(get_db)):
    noted = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id).first()

    if not noted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    return noted


@router.put("/{id}")
def updata(id : int,pycl :  scheme.pydataupdate, db : Session = Depends(get_db)):
    putdata = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id).first()

    if not putdata:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    

    for keys,values in pycl.dict(exclude_none=True).items():
        setattr(putdata , keys , values)
    db.commit()
    db.refresh(putdata)
    return putdata



@router.delete("/{id}")
def destroy(id : int,db : Session = Depends(get_db)):
    dele = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id)

    if dele.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    dele.delete()
    db.commit(dele)

    return {"detail":"Delete the data"}

