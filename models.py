from .database import Base , engine
from sqlalchemy import Column , Integer , String 

#---------------------------------------------------------------------------
#           Sqlalchamey form Data is define that go into database
#---------------------------------------------------------------------------

class SQldata(Base):
    __tablename__ = "Mindgoal"

    id = Column(Integer ,primary_key=True , index=True)
    name = Column(String)
    email = Column(String , unique=True)
    passwd = Column(String)

Base.metadata.create_all(engine)