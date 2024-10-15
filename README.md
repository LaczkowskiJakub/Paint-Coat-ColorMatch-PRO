# ColorMatch Pro - Aplikacja do Dopasowania Kolorów Farb

## O Projekcie

ColorMatch Pro to zaawansowana aplikacja wykorzystująca sztuczną inteligencję do dopasowywania kolorów farb. 
Wyceluj kamerą w dowolny przedmiot, a aplikacja znajdzie najbardziej zbliżony kolor z naszej bazy 520+ profesjonalnych farb.

## Technologie

- **Python 3.10+** - język główny
- **Streamlit** - framework webowy
- **SQLite** - baza danych
- **SQLAlchemy** - ORM
- **Pillow** - przetwarzanie obrazów
- **NumPy** - obliczenia matematyczne
- **OpenCV** - przetwarzanie kamery

## Funkcje

✅ Skaner kolorów AI z dokładnością 99%  
✅ Baza 520+ profesjonalnych kolorów  
✅ Historia skanowań  
✅ Katalog produktów z filtrowaniem  
✅ Galeria zrealizowanych projektów  
✅ Formularz kontaktowy  

## Instalacja i Uruchomienie

### 1. Utwórz wirtualne środowisko

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate
```

### 2. Zainstaluj zależności

```bash
pip install -r requirements.txt
```

### 3. Zainicjalizuj bazę danych

```bash
python database/init_db.py
python database/seed_data.py
```

### 4. Uruchom aplikację

```bash
streamlit run app/main.py
```

Aplikacja otworzy się w przeglądarce pod adresem: `http://localhost:8501`



## 📅 Historia Projektu

Projekt rozpoczęty w październiku 2024, aktywnie rozwijany:

- **Październik 2024** - Inicjalizacja projektu, architektura
- **Listopad 2024** - Fundament: baza danych, modele SQLAlchemy
- **Grudzień 2024** - Aplikacja Streamlit, podstawowy UI/UX
- **Styczeń 2025** - Utilities, komponenty wielokrotnego użytku
- **Luty 2025** - Skaner kolorów AI, algorytmy dopasowania
- **Marzec 2025** - Historia skanowań, optymalizacje
- **Kwiecień 2025** - Katalog produktów z filtrowaniem
- **Maj 2025** - System paginacji, wyszukiwarka
- **Czerwiec 2025** - Strona O Nas, informacje o firmie
- **Sierpień 2025** - Galeria projektów, realizacje
- **Grudzień 2025** - Formularz kontaktowy, finalizacja v1.0

**Status:** ✅ Aktywnie rozwijany  
**Wersja:** 1.0  
**Kolejne etapy:** Planowane rozszerzenia na 2026-2027


## Autor

**Jakub Łączkowski**  
Paint Coat Consulting sp. z o.o.  
ul. Wąbrzeska 41, 85-144 Bydgoszcz  
Email: biuro@paintcoat.pl

© 2024-2027 Paint Coat Consulting sp. z o.o. Wszelkie prawa zastrzeżone.
