from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base


Ul = "mysql+pymysql://root:ahmad201730@localhost:3306/collage"
engine = create_engine(Ul)
sessionlocated = sessionmaker(autoflush=False , bind=engine)
Base = declarative_base()



def get_db():
    db = sessionlocated()
    try:
        yield db
    finally:
        db.close()

