# Analiza i Bazy Danych 📊

Repozytorium zawiera materiały z przedmiotu **Analiza i Bazy Danych** (AiBD) - semestr 5, Akademia Górniczo-Hutnicza.

## 📚 Opis przedmiotu

Przedmiot obejmuje:
- **Analiza danych** - eksploracja, wizualizacja i interpretacja danych
- **Bazy danych** - projektowanie, modelowanie i zapytania SQL
- **Modelowanie statystyczne** - regresja liniowa, uogólnione modele liniowe (GLM)
- **Clustering** - metody grupowania i klasyfikacji danych

## 🗂️ Struktura projektu

```
AiBD/
├── lab5-linear/              # Lab 5: Analiza i regresja liniowa
│   ├── linear.ipynb          # Notebook z analizą regresji liniowej
│   ├── example.ipynb         # Przykłady i ćwiczenia
│   ├── beauty.csv            # Dataset - Beauty
│   ├── exercise.csv          # Dataset - Exercise
│   └── kidiq.csv             # Dataset - Kid IQ
│
├── lab06-clustering/         # Lab 6: Klasteryzacja i analiza skupień
│   ├── cwiczenia_klasteryzacja.ipynb  # Ćwiczenia z klasteryzacji
│   ├── raport.ipynb          # Raport z wyników
│   └── *.png                 # Wykresy diagnostyczne
│
├── lab07-sql-posix/          # Lab 7: Bazy danych i SQL
│   ├── main.py               # Funkcje do połączenia z bazą PostgreSQL
│   ├── test_main.py          # Testy jednostkowe
│   ├── sprawozdanie.ipynb    # Raport z zadań SQL
│   ├── bazy.ipynb            # Notebook z zapytaniami SQL
│   ├── expected              # Pliki testowe
│   └── schema_diagram.png    # Diagram schematu bazy danych
│
├── lab-glm/                  # Lab dla GLM: Uogólnione modele liniowe
│   ├── glm.ipynb             # Notebook z analizą GLM
│   ├── example.ipynb         # Przykłady i porównania
│   ├── titanic.csv           # Dataset - Titanic
│   └── *.png                 # Wykresy wyników
│
├── venv/                     # Wirtualne środowisko Python
└── README.md                 # Ten plik
```

## 🔧 Wymagania

- **Python 3.8+**
- **Jupyter Notebook / VS Code**
- **Biblioteki:**
  - `pandas` - analiza i manipulacja danych
  - `numpy` - obliczenia numeryczne
  - `matplotlib` & `seaborn` - wizualizacja
  - `scikit-learn` - machine learning
  - `scipy` - obliczenia statystyczne
  - `sqlalchemy` - ORM i połączenia z bazami
  - `psycopg2` - driver PostgreSQL

## 📋 Zainstalowane pakiety

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy sqlalchemy psycopg2-binary
```

## 🚀 Quick Start

### Aktywacja środowiska

```bash
source venv/bin/activate          # Linux/macOS
venv\Scripts\activate             # Windows
```

### Uruchomienie notebooków

1. Otwórz VS Code
2. Wybierz Python kernel z wirtualnego środowiska
3. Otwórz dowolny notebook (.ipynb) i uruchom komórki

## 🧪 Uruchamianie testów

```bash
# Lab 7 - Testy SQL
cd lab07-sql-posix/
python -m pytest test_main.py -v
```

## 📖 Zawartość laboratorium

### Lab 5: Regresja Liniowa
- Analiza zależności między zmiennymi
- Modele regresji liniowej
- Diagnostyka modelu
- Transformacje danych

**Pliki:**
- `linear.ipynb` - Kompletna analiza regresji liniowej
- `example.ipynb` - Przykłady i porównania
- Datasets: beauty.csv, exercise.csv, kidiq.csv

### Lab 6: Klasteryzacja
- Metody klasteryzacji (k-means, hierarchiczna)
- Diagnostyka skupień
- Wizualizacja wyników

**Pliki:**
- `cwiczenia_klasteryzacja.ipynb` - Praktyczne ćwiczenia
- `raport.ipynb` - Raport z wyników
- Wykresy diagnostyczne (PNG)

### Lab 7: Bazy Danych SQL
Połączenie z bazą PostgreSQL i wykonanie:
- Zapytań SELECT z WHERE, ORDER BY, DISTINCT
- Agregacji GROUP BY, HAVING
- Złączeń JOIN
- Zaawansowanych operacji na danych

**Dane do połączenia:**
```
Host: pgsql-196447.vipserv.org
Port: 5432
User: wbauer_adb
Password: adb2020
Database: wbauer_adb_2023
```

**Pliki:**
- `main.py` - Funkcje do połączenia i zapytań
- `test_main.py` - 13+ testów jednostkowych
- `bazy.ipynb` & `bazy(1).ipynb` - Notebooki z zapytaniami
- `sprawozdanie.ipynb` - Raport z rozwiązań
- `schema_diagram.png` - Diagram schematu bazy

### Lab GLM: Uogólnione Modele Liniowe
- Modele logistyczne dla danych binarnych
- Regresja Poissona
- Interpretacja wyników
- Porobienie z dataset Titanic

**Pliki:**
- `glm.ipynb` - Kompletna analiza GLM
- `example.ipynb` - Przykłady i porównania
- `titanic.csv` - Royal Mail Steamship Titanic dataset
- Wykresy wyników (PNG)

## 💡 Uwagi

- Wszystkie notebooki Jupyter zawierają detailowe komentarze i objaśnienia
- Kod jest na poziomie studenta 3 roku automatyki (podstawowa wiedza Python)
- Każde laboratorium zawiera zarówno teoretyczne przykłady jak i praktyczne ćwiczenia
- Dataset'y są zawarte w repozytoriach

## 📝 Autor

Łukasz - AiBD, Semestr 5, AGH

## 📄 Licencja

Ten projekt jest dostępny na potrzeby edukacyjne.

---

**Ostatnia aktualizacja:** Kwiecień 2026

Zapytania są dobrze sformatowane i łatwe do zrozumienia dla studenta na tym poziomie.
