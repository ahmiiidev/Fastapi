from sqlalchemy import Column , String , Integer,ForeignKey
from sqlalchemy.orm import relationship
from .database import Base ,engine


class SQlalchemy(Base):
    __tablename__="Blog"

    id = Column(Integer , primary_key=True , index=True)
    title = Column(String(100))
    body = Column(String(100))
    user_id = Column(Integer , ForeignKey("Users.id"))

    UsersUse = relationship("SQldataUsers" , back_populates="BlogUse")

class SQldataUsers(Base):
    __tablename__ = "Users"

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String(100))
    email = Column(String(100) , unique=True)
    password = Column(String(100))

    BlogUse = relationship("SQlalchemy",back_populates="UsersUse")
    

Base.metadata.create_all(engine)
