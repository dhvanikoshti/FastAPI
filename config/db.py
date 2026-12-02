import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

load_dotenv()

DATABASE_URL=os.getenv("DATABASE_URL")

engine=create_engine(DATABASE_URL)   # defines how to connect to PostgreSQL
sessionlocal=sessionmaker(bind=engine)
Base = declarative_base()

db=sessionlocal()
