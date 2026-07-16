#SQLAlchemy is an ORM built upon SQLite which allows us to use python similar language instead of traditional SQL syntax to access the dtabase and do the tasks


from fastapi import Depends
from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import sessionmaker,declarative_base,Session

from fastapi import FastAPI
app = FastAPI()

DATABASE_URL = "sqlite:///test.db" #Path of Database

# similar to conn of sqlite, it creates a Connection engine for SQLite with python
# connect_args={"check_same_thread":False} -> This is used to allow multiple threads to access the database
engine = create_engine(DATABASE_URL,
    connect_args={"check_same_thread":False}    
)

sessionLocal = sessionmaker(bind = engine) # similar to cursor , which allows to pass query and get results


Base = declarative_base()

# Model Definiton (Table Definition)
class Item(Base): 
    __tablename__ = "items"

    id = Column(Integer, primary_key=True,index = True)
    name = Column(String)
    description = Column(String)

Base.metadata.create_all(bind = engine) # this creates a database table based on the model


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home(db:Session = Depends(get_db)):
    return{
        "message":"DB connection Established"
    }
