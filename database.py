import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL:
    engine = create_engine(DATABASE_URL)
else:
    # fallback to sqlite for quick start; store DB in ./data/app.db (bind-mounted in Docker)
    os.makedirs('data', exist_ok=True)
    engine = create_engine('sqlite:///data/app.db', connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
