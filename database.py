from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker,declarative_base


#---------------------------------------------------------------------------
#              Connection B/W Database and Fastapi
#---------------------------------------------------------------------------

Ul =  ""
engine = create_engine(Ul)
Sessionlocated = sessionmaker(autoflush=False , bind=engine)
Base = declarative_base()
