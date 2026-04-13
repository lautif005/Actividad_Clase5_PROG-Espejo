from sqlmodel import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:tutuca05@localhost:5432/ordenes_db"

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
