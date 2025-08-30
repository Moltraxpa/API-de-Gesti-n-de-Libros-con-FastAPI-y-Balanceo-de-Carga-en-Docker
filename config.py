import os
from sqlmodel import SQLModel, create_engine

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/booksdb")
engine = create_engine(DATABASE_URL, pool_size=10, max_overflow=20, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)