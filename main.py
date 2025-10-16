from fastapi import FastAPI,status,HTTPException,Depends
from sqlalchemy.orm import Session
from . import models , scheme , passwordhash
from .database import sessionlocated
from typing import List


app = FastAPI()

def get_db():
    db = sessionlocated()
    try:
        yield db
    finally:
        db.close()
    
@app.post("/poste" , status_code=status.HTTP_201_CREATED,tags=["Blogs"])
def posted(pycal : scheme.pydata , db : Session = Depends(get_db)):
    pos = db.query(models.SQlalchemy).filter(models.SQlalchemy.title == pycal.title and models.SQlalchemy.body == pycal.body).first()

    if pos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    

    newpos = models.SQlalchemy(**pycal.dict(),user_id=1)
    db.add(newpos)
    db.commit()
    db.refresh(newpos)
    return newpos
    

@app.get("/getter",response_model=list[scheme.showblog], tags=["Blogs"])
def gett(db : Session = Depends(get_db)):
    return db.query(models.SQlalchemy).all()
    # bloge = db.query(models.SQlalchemy).all()
    # return scheme.showblog(bloge)


@app.get("/get/{id}" ,response_model=scheme.showblog, tags=["Blogs"])
def getting(id : int,db : Session = Depends(get_db)):
    noted = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id).first()

    if not noted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    return noted
    # return scheme.showblog.model_validate(noted)

    # return scheme.showblog.model_validate(noted)


@app.put("/put/{id}" , tags=["Blogs"])
def updata(id : int,pycl :  scheme.pydataupdate, db : Session = Depends(get_db)):
    putdata = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id).first()

    if not putdata:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    

    for keys,values in pycl.dict(exclude_none=True).items():
        setattr(putdata , keys , values)
    db.commit()
    db.refresh(putdata)
    return putdata


@app.delete("/delete/{id}" , tags=["Blogs"])
def destroy(id : int,db : Session = Depends(get_db)):
    dele = db.query(models.SQlalchemy).filter(models.SQlalchemy.id == id)

    if dele.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    dele.delete()
    db.commit(dele)

    return {"detail":"Delete the data"}




@app.post("/postedUser" , status_code=status.HTTP_201_CREATED,response_model=scheme.ShowUser ,tags=["Users"])
def pos_user(pycaluser : scheme.pyUsers , db : Session = Depends(get_db)):
    pos = db.query(models.SQldataUsers).filter(models.SQldataUsers.email == pycaluser.email).first()

    if pos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")
    
    pycaluser.password = passwordhash.hashed(pycaluser.password)
    user_pos = models.SQldataUsers(**pycaluser.dict())
    db.add(user_pos)
    db.commit()
    db.refresh(user_pos)
    return user_pos


@app.get("/getUser/{id}" ,response_model=scheme.ShowUser, tags=["Users"])
def get_user(id : int,db : Session = Depends(get_db)):
    getu = db.query(models.SQldataUsers).filter(models.SQldataUsers.id == id).first()

    if not getu:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="Invalid Syntax")

    return getu