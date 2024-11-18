from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Ścieżka do bazy danych
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'data', 'colormatch.db')

# Upewnij się, że folder data istnieje
os.makedirs(os.path.join(BASE_DIR, 'data'), exist_ok=True)

# Silnik SQLAlchemy
DATABASE_URL = f'sqlite:///{DB_PATH}'
engine = create_engine(DATABASE_URL, echo=False)

# Sesja
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Baza dla modeli
Base = declarative_base()

def get_db():
    """Funkcja pomocnicza do uzyskania sesji bazy danych"""
    db = SessionLocal()
    try:
        return db
    finally:
        pass

def create_all_tables():
    """Tworzy wszystkie tabele w bazie danych"""
    Base.metadata.create_all(bind=engine)
    print("✅ Wszystkie tabele zostały utworzone!")

def drop_all_tables():
    """Usuwa wszystkie tabele (ostrożnie!)"""
    Base.metadata.drop_all(bind=engine)
    print("⚠️  Wszystkie tabele zostały usunięte!")
