from fastapi import status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from .. import models , scheme 
from ..database import get_db
from ..repository import blog



router = APIRouter(
    prefix="/Blog",
    tags=["Blog"]
)



@router.post("/" , status_code=status.HTTP_201_CREATED)
def posted(pycal : scheme.pydata , db : Session = Depends(get_db)):
    return blog.created(pycal, db)




@router.get("/",response_model=list[scheme.showblog])
def gett(db : Session = Depends(get_db)):
    return blog.get_all(db)
    
    


@router.get("/{id}" ,response_model=scheme.showblog)
def getting(id : int,db : Session = Depends(get_db)):
    return blog.seen(id , db)




@router.put("/{id}")
def updata(id : int,pycl :  scheme.pydataupdate, db : Session = Depends(get_db)):
    return blog.updataed(id, pycl, db)
   



@router.delete("/{id}")
def destroy(id : int,db : Session = Depends(get_db)):
    return blog.Delet(id , db)
