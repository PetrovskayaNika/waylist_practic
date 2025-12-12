import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL:
    engine = create_engine(DATABASE_URL)
else:
    os.makedirs('data', exist_ok=True)
    db_path = os.path.join('data', 'app.db')
    engine = create_engine(f'sqlite:///{db_path}', connect_args={"check_same_thread": False})

try:
    conn = engine.connect()
    conn.close()
except Exception:
    import tempfile
    temp_db = os.path.join(tempfile.gettempdir(), 'waylist_app.db')
    engine = create_engine(f'sqlite:///{temp_db}', connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
