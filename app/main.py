import streamlit as st
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.connection import SessionLocal
from models.colors import Color
from utils.image_processor import extract_color_from_image
from utils.color_matcher import find_closest_colors

st.set_page_config(page_title="ColorMatch Pro", page_icon="🎨", layout="wide")

# CSS
st.markdown("""
<style>
.stButton>button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    padding: 0.75rem 2rem;
    border-radius: 10px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 🎨 ColorMatch Pro")
    st.markdown("**Paint Coat Consulting**")
    st.markdown("---")
    page = st.radio("Menu:", ["🏠 Start", "📸 Skaner", "🎨 Produkty", "📧 Kontakt"])

# Strona główna
if "Start" in page:
    st.markdown("# 🎨 ColorMatch Pro")
    st.markdown("### Znajdź Idealny Kolor Dla Twojego Domu")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("📸 **Skaner AI**\n\nZeskanuj kolor z dowolnego przedmiotu")
    with col2:
        st.info("🎨 **520+ Kolorów**\n\nNajwiększa baza profesjonalnych farb")
    with col3:
        st.info("🛡️ **Gwarancja**\n\nCertyfikowane produkty")
    
    db = SessionLocal()
    colors_count = db.query(Color).count()
    db.close()
    
    st.markdown(f"### 📊 Statystyki")
    col1, col2, col3 = st.columns(3)
    col1.metric("Kolory w bazie", colors_count)
    col2.metric("Zadowoleni klienci", "50,000+")
    col3.metric("Dokładność AI", "99%")

# Skaner
elif "Skaner" in page:
    st.markdown("# 📸 Skaner Kolorów AI")
    
    camera_photo = st.camera_input("Zrób zdjęcie przedmiotu")
    
    if camera_photo:
        try:
            detected_hex, detected_rgb, confidence = extract_color_from_image(camera_photo)
            
            st.success("✅ Kolor wykryty!")
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""
                <div style='background-color: {detected_hex}; height: 200px; 
                     border-radius: 10px; border: 3px solid #ddd;'></div>
                <p><strong>HEX:</strong> {detected_hex}</p>
                <p><strong>RGB:</strong> {detected_rgb}</p>
                <p><strong>Pewność:</strong> {confidence:.1f}%</p>
                """, unsafe_allow_html=True)
            
            with col2:
                matched = find_closest_colors(detected_rgb, limit=3)
                st.markdown("### 🎯 Dopasowane kolory:")
                
                for match in matched:
                    color = match['color']
                    st.markdown(f"""
                    <div style='background: white; padding: 1rem; border-radius: 10px; 
                         margin: 0.5rem 0; border: 2px solid #ddd;'>
                        <div style='background-color: {color['hex']}; height: 60px; 
                             border-radius: 8px; margin-bottom: 0.5rem;'></div>
                        <h4>{color['name']}</h4>
                        <p>Kod: {color['code']} | Dokładność: {match['accuracy']}%</p>
                        <p><strong>{color['price']} zł</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Błąd: {e}")

# Produkty
elif "Produkty" in page:
    st.markdown("# 🎨 Nasze Kolory")
    
    db = SessionLocal()
    colors = db.query(Color).limit(20).all()
    
    for i in range(0, len(colors), 4):
        cols = st.columns(4)
        for j, col in enumerate(cols):
            if i+j < len(colors):
                c = colors[i+j]
                with col:
                    st.markdown(f"""
                    <div style='background: white; padding: 1rem; border-radius: 10px;'>
                        <div style='background-color: {c.hex_code}; height: 100px; 
                             border-radius: 8px;'></div>
                        <h4>{c.name}</h4>
                        <p>{c.code}</p>
                        <p><strong>{c.price} zł</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
    db.close()

# Kontakt
else:
    st.markdown("# 📧 Kontakt")
    st.markdown("""
    **Paint Coat Consulting sp. z o.o.**  
    ul. Wąbrzeska 41  
    85-144 Bydgoszcz  
    
    📧 Email: biuro@paintcoat.pl  
    📞 Tel: +48 52 123 45 67
    """)
    
    with st.form("contact"):
        name = st.text_input("Imię i Nazwisko *")
        email = st.text_input("Email *")
        message = st.text_area("Wiadomość *")
        if st.form_submit_button("Wyślij"):
            if name and email and message:
                st.success("✅ Wiadomość wysłana!")
            else:
                st.warning("Wypełnij wszystkie pola!")

st.markdown("---")
st.markdown("© 2024-2027 Paint Coat Consulting sp. z o.o. | Autor: Jakub Łączkowski")
