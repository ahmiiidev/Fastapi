
from sqlalchemy.orm import Session 
from fastapi import FastAPI , HTTPException ,status ,Depends
from . import scheme ,models
from .database import Sessionlocated

#it main file its Fastapi Function

app = FastAPI()

def get_db():
    db = Sessionlocated()
    try:
        yield db
    finally:
        db.close()

#---------------------------------------------------------------------------
#                           Send data to database
#---------------------------------------------------------------------------

@app.post("/get")
def gett(pycal : scheme.pydata,db : Session = Depends(get_db)):
    getcal = db.query(models.SQldata).filter(models.SQldata.email == pycal.email).first()

    if getcal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")

    newdata = models.SQldata(**pycal.dict())
    db.add(newdata)
    db.commit()
    db.refresh(newdata)
    return newdata

#---------------------------------------------------------------------------
#                           get all data in data base
#---------------------------------------------------------------------------

@app.get("/")
def see(db : Session = Depends(get_db)):
    return db.query(models.SQldata).all()

#---------------------------------------------------------------------------
#                           get data by id
#---------------------------------------------------------------------------

@app.get("/seen/{id}")
def seen(id : int,db : Session = Depends(get_db)):
    calseen = db.query(models.SQldata).filter(models.SQldata.id == id).first()

    if not calseen:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")

    return calseen

#---------------------------------------------------------------------------
#                           Update data from database
#---------------------------------------------------------------------------

@app.put("/upto/{id}")
def updat(id : int , pycl : scheme.pydataupdate , db : Session = Depends(get_db)):
    updata = db.query(models.SQldata).filter(models.SQldata.id == id).first()

    if not updata:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")

    for keeys , vlue in pycl.dict(exclude_none=True).items():
        setattr(updata , keeys ,vlue)
    
    db.commit()
    db.refresh(updata)
    return updata

#---------------------------------------------------------------------------
#                           Delete data From database
#---------------------------------------------------------------------------

@app.delete("/Dele/{id}")
def Destroy(id : int,db : Session = Depends(get_db)):
    delet = db.query(models.SQldata).filter(models.SQldata.id == id)

    if not delet.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    delet.delete()
    db.commit()

    return {"Detail":"My net work is deleted"}

#---------------------------------------------------------------------------