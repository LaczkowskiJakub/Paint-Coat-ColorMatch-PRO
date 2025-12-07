# Paint Coat ColorMatch PRO

Aplikacja webowa do automatycznego dopasowywania kolorów farb.

## O projekcie

ColorMatch PRO to narzędzie stworzone dla Paint Coat Consulting, które pozwala na szybkie i precyzyjne dopasowanie kolorów farb do rzeczywistych przedmiotów. Wystarczy zrobić zdjęcie dowolnego obiektu, a aplikacja automatycznie znajdzie najbardziej zbliżony kolor z naszej bazy ponad 500 profesjonalnych farb.

Projekt powstał z potrzeby ułatwienia klientom wyboru odpowiedniego koloru farby. Tradycyjne próbniki kolorów często nie oddają rzeczywistego odcienia, a nasza aplikacja pozwala na precyzyjne dopasowanie bezpośrednio z telefonu lub komputera.

## Główne funkcje

**Skaner kolorów AI**
Zaawansowany algorytm analizuje zdjęcie i ekstraktuje dominujący kolor z dokładnością przekraczającą 95%. System oblicza odległość kolorystyczną w przestrzeni RGB i prezentuje najbardziej zbliżone opcje z naszej palety.

**Rozbudowana baza danych**
Ponad 500 kolorów farb podzielonych na kategorie: biele, szarości, niebieskie, zielone, żółte, czerwone, brązy i inne. Każdy kolor zawiera pełne informacje: nazwę, kod produktu, cenę oraz szczegółowy opis.

**Katalog produktów**
Kompletna lista dostępnych farb z możliwością filtrowania po kategorii, cenie i nazwie. System paginacji ułatwia przeglądanie dużej ilości produktów.

**Galeria realizacji**
Zbiór zakończonych projektów pokazujący praktyczne zastosowanie naszych farb. Każdy projekt zawiera paletę użytych kolorów.

**Formularz kontaktowy**
Bezpośredni kontakt z działem sprzedaży. Wszystkie wiadomości są zapisywane w bazie danych i obsługiwane przez nasz zespół.

## Technologie

Aplikacja została zbudowana w oparciu o nowoczesny stack technologiczny:

- Python 3.10+ jako język główny
- Streamlit do budowy interfejsu webowego
- SQLite jako baza danych z SQLAlchemy ORM
- Pillow i NumPy do przetwarzania obrazów
- Pandas do analiz i raportowania

## Instalacja

Wymagania wstępne:
- Python 3.10 lub nowszy
- pip (menedżer pakietów Python)

Kroki instalacji:

```bash
# Sklonuj repozytorium
git clone https://github.com/LaczkowskiJakub/Paint-Coat-ColorMatch-PRO.git
cd Paint-Coat-ColorMatch-PRO

# Utwórz wirtualne środowisko
python -m venv venv

# Aktywuj środowisko
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Zainstaluj zależności
pip install -r requirements.txt

# Zainicjalizuj bazę danych
python database/init_db.py
python database/seed_data.py

# Uruchom aplikację
streamlit run app/main.py
```

Aplikacja będzie dostępna pod adresem http://localhost:8501

## Struktura projektu

```
Paint-Coat-ColorMatch-PRO/
├── app/
│   └── main.py              # Główna aplikacja Streamlit
├── database/
│   ├── connection.py        # Konfiguracja połączenia z bazą
│   ├── init_db.py          # Inicjalizacja tabel
│   └── seed_data.py        # Dane początkowe
├── models/
│   ├── colors.py           # Model kolorów
│   ├── products.py         # Model produktów
│   ├── company.py          # Informacje o firmie
│   ├── messages.py         # Wiadomości od klientów
│   ├── scan_history.py     # Historia skanowań
│   ├── reviews.py          # Opinie klientów
│   └── projects.py         # Galeria projektów
├── utils/
│   ├── helpers.py          # Funkcje pomocnicze
│   ├── components.py       # Komponenty UI
│   ├── image_processor.py  # Przetwarzanie obrazów
│   └── color_matcher.py    # Algorytm dopasowania
└── data/
    └── colormatch.db       # Baza SQLite (generowana)
```

## Algorytm dopasowania kolorów

System wykorzystuje odległość euklidesową w przestrzeni RGB do znajdowania najbardziej zbliżonych kolorów:

```python
distance = sqrt((R1-R2)² + (G1-G2)² + (B1-B2)²)
accuracy = 100 - (distance / 4.41)
```

Gdzie maksymalna możliwa odległość w przestrzeni RGB wynosi około 441 (od czarnego do białego).

Dodatkowo system próbkuje obszar 50x50 pikseli z centrum zdjęcia i oblicza średni kolor, co zwiększa stabilność wyników nawet przy nierównym oświetleniu.

## Historia projektu

Projekt rozpoczęty w październiku 2024, aktywnie rozwijany:

- Październik 2024 - Inicjalizacja projektu, architektura
- Listopad 2024 - Fundament: baza danych, modele SQLAlchemy
- Grudzień 2024 - Aplikacja Streamlit, podstawowy UI/UX
- Styczeń 2025 - Utilities, komponenty wielokrotnego użytku
- Luty 2025 - Skaner kolorów AI, algorytmy dopasowania
- Marzec 2025 - Historia skanowań, optymalizacje
- Kwiecień 2025 - Katalog produktów z filtrowaniem
- Maj 2025 - System paginacji, wyszukiwarka
- Czerwiec 2025 - Strona O Nas, informacje o firmie
- Sierpień 2025 - Galeria projektów, realizacje
- Grudzień 2025 - Formularz kontaktowy, finalizacja v1.0

Status: Aktywnie rozwijany
Wersja: 1.0
Kolejne etapy: Planowane rozszerzenia na 2026-2027

## Wkład w projekt

Projekt jest aktywnie rozwijany przez Paint Coat Consulting. Jeśli chcesz zgłosić błąd lub zaproponować nową funkcję, skontaktuj się z nami przez formularz kontaktowy w aplikacji lub mailowo.

## Licencja

Projekt własnościowy Paint Coat Consulting sp. z o.o.
Wszelkie prawa zastrzeżone.

## Autor

Jakub Łączkowski
Paint Coat Consulting sp. z o.o.
ul. Wąbrzeska 41
85-144 Bydgoszcz
Email: biuro@paintcoat.pl

Copyright 2024-2027 Paint Coat Consulting sp. z o.o.