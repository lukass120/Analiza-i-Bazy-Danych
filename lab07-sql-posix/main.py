# =================================  TESTY  ===================================
# Testy do tego pliku zostały podzielone na dwie kategorie:
#
#  1. `..._invalid_input`:
#     - Sprawdzające poprawną obsługę nieprawidłowych danych wejściowych.
#
#  2. `..._correct_solution`:
#     - Weryfikujące poprawność wyników dla prawidłowych danych wejściowych.
# =============================================================================
import pandas as pd
from sqlalchemy import URL, create_engine, text
import re

db_url = URL.create(
    drivername="postgresql+psycopg2",
    username="wbauer_adb",
    password="adb2020",
    host="pgsql-196447.vipserv.org",
    port=5432,
    database="wbauer_adb_2023",
)
engine = create_engine(db_url)


def film_in_category(
    category: int | str, case_sensitive: bool = True
) -> pd.DataFrame | None:
    """Funkcja zwracająca wynik zapytania do bazy o tytuł filmu, język, oraz
    kategorię dla zadanego:
        - id: jeżeli `category` jest typu `int`
        - name: jeżeli `category` jest typu `str`

    Przykład wynikowej tabeli:
    |   |      title      | language | category |
    |---|-----------------|----------|----------|
    |0  |Amadeus Holy     |English   |Action    |
    |1  |American Circus  |English   |Action    |

    Tabela wynikowa powinna być posortowana w kolejności:
        - tytuł filmu (alfabetycznie),
        - język (alfabetycznie).

    Args:
        category (int | str): Nazwa lub id kategorii filmowej.
        case_sensitive (bool): Flaga informująca czy nazwa kategorii ma być
            czuła na wielkość liter (domyślnie `True`).

    Returns:
        pd.DataFrame: DataFrame zawierający wyniki zapytania.
        Jeżeli dane wejściowe są niepoprawne funkcja zwraca `None`.
    """
    if isinstance(category, int):
        query = """
        SELECT f.title, l.name as language, c.name as category
        FROM film f
        INNER JOIN language l ON f.language_id = l.language_id
        INNER JOIN film_category fc ON f.film_id = fc.film_id
        INNER JOIN category c ON fc.category_id = c.category_id
        WHERE c.category_id = :category_id
        ORDER BY f.title, l.name
        """
        with engine.connect() as conn:
            result = pd.read_sql(text(query), conn, params={"category_id": category})
        return result if not result.empty else result
    elif isinstance(category, str):
        if case_sensitive:
            query = """
            SELECT f.title, l.name as language, c.name as category
            FROM film f
            INNER JOIN language l ON f.language_id = l.language_id
            INNER JOIN film_category fc ON f.film_id = fc.film_id
            INNER JOIN category c ON fc.category_id = c.category_id
            WHERE c.name = :category_name
            ORDER BY f.title, l.name
            """
        else:
            query = """
            SELECT f.title, l.name as language, c.name as category
            FROM film f
            INNER JOIN language l ON f.language_id = l.language_id
            INNER JOIN film_category fc ON f.film_id = fc.film_id
            INNER JOIN category c ON fc.category_id = c.category_id
            WHERE LOWER(c.name) = LOWER(:category_name)
            ORDER BY f.title, l.name
            """
        with engine.connect() as conn:
            result = pd.read_sql(text(query), conn, params={"category_name": category})
        return result
    else:
        return None


def film_cast(title: str) -> pd.DataFrame | None:
    """Funkcja zwracająca wynik zapytania do bazy o obsadę filmu o zadanym 
    tytule.

    Przykład wynikowej tabeli:
    |   | first_name | last_name |
    |---|------------|-----------|
    |0	|Val         |Bolger     |
    |1  |Penelope    |Cronyn     |

    Tabela wynikowa powinna być posortowana w kolejności:
        - nazwisko aktora (alfabetycznie),
        - imię aktora (alfabetycznie).

    Args:
        title (str): Tytuł filmu.

    Returns:
        pd.DataFrame: DataFrame zawierający wyniki zapytania.
        Jeżeli dane wejściowe są niepoprawne funkcja zwraca `None`.
    """
    if not isinstance(title, str) or not title.strip():
        return None
    
    query = """
    SELECT a.first_name, a.last_name
    FROM actor a
    INNER JOIN film_actor fa ON a.actor_id = fa.actor_id
    INNER JOIN film f ON fa.film_id = f.film_id
    WHERE f.title = :title
    ORDER BY a.last_name, a.first_name
    """
    with engine.connect() as conn:
        result = pd.read_sql(text(query), conn, params={"title": title})
    return result


def film_title_case_insensitive(words: list[str]) -> pd.DataFrame | None:
    """Funkcja zwracająca wynik zapytania do bazy o tytuły filmów zawierających
    conajmniej jedno z podanych słów z listy `words`, bez uwzględniania
    wielkości liter.

    Przykład wynikowej tabeli:
    |   |    title    |
    |---|-------------|
    |0  |Amadeus Holy |
    |1  |Holy Tadpole |

    Tabela wynikowa powinna być posortowana w kolejności:
        - tytuł filmu (alfabetycznie).

    Args:
        words (list[str]): Lista wyrażeń do wyszukania w tytułach filmów.

    Returns:
        pd.DataFrame: DataFrame zawierający wyniki zapytania.
        Jeżeli dane wejściowe są niepoprawne funkcja zwraca `None`.

    """
    if not isinstance(words, list) or len(words) == 0:
        return None
    
    # Validate that all elements are strings
    if not all(isinstance(w, str) for w in words):
        return None
    
    # Get all films from database
    with engine.connect() as conn:
        result = pd.read_sql(text("SELECT DISTINCT f.title FROM film f ORDER BY f.title"), conn)
    
    # Filter by checking if title contains any word (case-insensitive, whole word match)
    title_words_split = result['title'].str.upper().str.split()
    words_upper = [w.upper() for w in words]
    
    mask = title_words_split.apply(lambda title_words: any(word in title_words for word in words_upper))
    filtered = result[mask].reset_index(drop=True)
    
    return filtered
