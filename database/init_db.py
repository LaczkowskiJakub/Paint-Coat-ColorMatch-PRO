import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.connection import create_all_tables, engine
from models.colors import Color
from models.products import Product
from models.company import CompanyInfo
from models.messages import Message
from models.scan_history import ScanHistory
from models.reviews import Review
from models.projects import Project

def init_database():
    print("🚀 Inicjalizacja bazy danych ColorMatch Pro...")
    print(f"📁 Lokalizacja bazy: {engine.url}")
    create_all_tables()
    print("✅ Baza danych zainicjalizowana!")
    print("💡 Następny krok: python database/seed_data.py")

if __name__ == "__main__":
    init_database()
