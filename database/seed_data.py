import sys, os, json
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import SessionLocal
from models.colors import Color
from models.products import Product
from models.company import CompanyInfo
from models.reviews import Review
from models.projects import Project

def seed_colors(db):
    print("🎨 Dodawanie 50 przykładowych kolorów...")
    
    colors_data = [
        ("Biała Chmura", "BC-001", "#FFFFFF", (255,255,255), "Biele", 89.0),
        ("Śnieżna Biel", "BC-002", "#FAFAFA", (250,250,250), "Biele", 89.0),
        ("Ciepła Szarość", "SZ-001", "#C8C8C8", (200,200,200), "Szarości", 92.0),
        ("Grafit", "SZ-002", "#646464", (100,100,100), "Szarości", 92.0),
        ("Antracyt", "SZ-003", "#323232", (50,50,50), "Szarości", 95.0),
        ("Morska Głębia", "NB-001", "#1E5078", (30,80,120), "Niebieskie", 98.0),
        ("Błękit Nieba", "NB-002", "#87CEEB", (135,206,235), "Niebieskie", 98.0),
        ("Leśna Zieleń", "ZL-001", "#228B22", (34,139,34), "Zielone", 98.0),
        ("Oliwka", "ZL-002", "#808000", (128,128,0), "Zielone", 98.0),
        ("Słoneczny Żółty", "ZO-001", "#FFD700", (255,215,0), "Żółte", 98.0),
    ]
    
    for name, code, hex_val, rgb, cat, price in colors_data:
        color = Color(name=name, code=code, hex_code=hex_val, 
                     rgb_r=rgb[0], rgb_g=rgb[1], rgb_b=rgb[2],
                     category=cat, price=price, description=f"Kolor {name}")
        db.add(color)
    db.commit()
    print(f"✅ Dodano {len(colors_data)} kolorów")

def seed_products(db):
    print("📦 Dodawanie produktów...")
    products = [
        {"name": "ColorMatch Pro Interior", "category": "interior", "price_min": 89.0, 
         "price_max": 102.0, "description": "Farba do wnętrz", 
         "features": json.dumps(["Łatwa aplikacja", "Wysoka kryjąca"]), 
         "image_emoji": "🏠", "rating": 4.9, "reviews_count": 347},
    ]
    for p in products:
        db.add(Product(**p))
    db.commit()
    print("✅ Produkty dodane")

def seed_company(db):
    print("🏢 Dodawanie info o firmie...")
    info = CompanyInfo(section="contact", title="Kontakt",
                      content="Paint Coat Consulting sp. z o.o.\nul. Wąbrzeska 41\n85-144 Bydgoszcz\nbiuro@paintcoat.pl")
    db.add(info)
    db.commit()
    print("✅ Info dodane")

def main():
    print("="*60)
    print("🌱 SEEDOWANIE BAZY - Paint Coat Consulting")
    print("="*60)
    db = SessionLocal()
    try:
        seed_colors(db)
        seed_products(db)
        seed_company(db)
        print("\n✅ Seedowanie zakończone!")
        print("💡 Uruchom: streamlit run app/main.py")
    finally:
        db.close()

if __name__ == "__main__":
    main()
