# database.py
from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker, declarative_base
import pymysql
from dotenv import load_dotenv
import os
load_dotenv() 
DB_PASS = os.getenv("password")
# Use pymysql as MySQL driver
pymysql.install_as_MySQLdb()

DATABASE_URL = f"mysql+pymysql://root:@localhost:3306/newschannel"

# Create engine
engine = create_engine(DATABASE_URL, echo=False)


# Create database session factory
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# Base class for ORM models
Base = declarative_base()


def insert_database(scrape_id):
    sql_query = text("""INSERT INTO final_table (scrape_id) VALUES (:scrape_id)""")
    
    with engine.connect() as connection:
        connection.execute(sql_query, {"scrape_id": scrape_id})
        connection.commit()


