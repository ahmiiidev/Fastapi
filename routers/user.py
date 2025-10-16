from fastapi import status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from .. import models , scheme , passwordhash
from ..database import get_db
from ..repository import User


router = APIRouter(
    prefix="/User",
    tags=["User"]
)


@router.post("/postedUser" , status_code=status.HTTP_201_CREATED,response_model=scheme.ShowUser )
def pos_user(pycaluser : scheme.pyUsers , db : Session = Depends(get_db)):
    return User.created(pycaluser , db)



@router.get("/getUser/{id}" ,response_model=scheme.ShowUser)
def get_user(id : int,db : Session = Depends(get_db)):
    return User.seeing(id ,db)
