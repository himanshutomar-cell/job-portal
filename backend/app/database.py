from sqlalchemy import create_engine                                # engine is use to establish a connection to the database        
from sqlalchemy.orm import sessionmaker, declarative_base           # sessionmaker is use to create a session for interacting with DB
from app.config import DATABASE_URL

# Create the database engine
engine = create_engine(DATABASE_URL)

# Create a session factory
SessionLocal = sessionmaker(              # sessionlocal is a factory for creating new session object 
    autocommit=False,                     # it means that the session will not save immediately after each operation, it wait for all group operations and then save
    autoflush=False,                      # it means that the session will not automatically make changes to the database until the operation is explicitely commited
    bind=engine                           # it means that the session will be bound to yhe engine created above, so that all the databse operations performed using this session will be executed aginst the DB saved in tha Database_URL
)

# Base class for all database models
Base = declarative_base()                 # every model will inherit from this base class, which allow SQLALCHEMY to automatically generate the necessary SQL statements for the DB tables 


# Dependency to get a database session
def get_db():                            # this is function use to create a new DB session for each request
    db = SessionLocal()
    try:
        yield db                         # it will yield a new session object that can be use to interact with the DB 
    finally:
        db.close()