# Pasjans – Gra konsolowa w Pythonie

## Sposób uruchomienia projektu

1. **Wymagania:**
   - Python 3.8 lub nowszy
   - Moduł `colorama` (do kolorowania kart)

2. **Instalacja wymaganych bibliotek:**

   W terminalu wpisz:

   ```bash
   pip install -r requirements.txt
   ```

3. **Uruchomienie gry:**

   W katalogu projektu uruchom:

   ```bash
   python game.py
   ```

---

## Instrukcje rozgrywki (sterowanie)

Po uruchomieniu gry należy wybrać poziom trudności:

- `easy` – dobierana jest 1 karta ze stosu
- `hard` – dobierane są 3 karty jednocześnie

### Dostępne komendy w trakcie gry:

| Komenda                | Opis                                                                 |
|------------------------|----------------------------------------------------------------------|
| `mv X Y N`             | Przenieś **N** kart z kolumny **X** do kolumny **Y**                |
| `draw`                 | Dobierz kartę/karty ze stosu rezerwowego                            |
| `waste N`              | Przenieś kartę z odrzuconych na kolumnę **N**                        |
| `found N`              | Przenieś kartę z kolumny **N** na stos końcowy (fundament)          |
| `undo`                 | Cofnij ostatni ruch (maksymalnie 3 ostatnie ruchy)                  |
| `help`                 | Wyświetl pomoc (listę komend)                                       |
| `quit`                 | Zakończ grę                                                          |

Gra kończy się, gdy wszystkie karty zostaną przeniesione do stosów końcowych. Wtedy zostanie zapisany wynik (liczba ruchów) do pliku `scores.txt`.

---

## Opis klas, modułów i metod

### Plik `game.py`

- **Funkcja `main()`** – Główna pętla gry. Obsługuje interakcję z użytkownikiem i wykonywanie komend.
- **Funkcja `clear_screen()`** – Czyści ekran konsoli (Windows/Linux).
- **Funkcja `print_menu()`** – Wyświetla dostępne komendy.
- Obsługuje logikę zwycięstwa, zapis wyników i cofanie ruchów.

---

### Plik `board.py` – Klasa `Board`

- **`columns`** – 7 kolumn, w których znajdują się karty gry.
- **`foundations`** – 4 stosy końcowe (fundamenty) dla każdego koloru.
- **`stock`** – Stos rezerwowy (zakryte karty).
- **`waste`** – Stos kart odrzuconych (dobranych ze stosu).
- **`setup()`** – Inicjalizuje grę i rozdaje karty.
- **`draw_card()` / `draw_from_stock()`** – Dobiera 1 lub 3 karty w zależności od trudności.
- **`move_column_to_column()`** – Przenosi karty między kolumnami, zgodnie z zasadami.
- **`move_waste_to_column()`** – Przenosi kartę z odrzuconych do kolumny.
- **`move_to_foundation()`** – Przenosi kartę na odpowiedni stos końcowy.
- **`is_won()`** – Sprawdza, czy gra została wygrana.
- **`get_state()` / `set_state()`** – Pobiera lub przywraca stan gry (do cofania ruchów).
- **`display()`** – Wyświetla aktualny stan gry z kolorowaniem kart.

---

### Plik `card.py` – Klasa `Card`

- **`rank`, `suit`, `face_up`** – Wartość, kolor i stan (zakryta/odkryta) karty.
- **`color()`** – Zwraca kolor (`red` dla ♥ i ♦, `black` dla ♠ i ♣).
- **`is_one_lower_than()`** – Sprawdza, czy karta może być ułożona na innej (w kolumnie).
- **`is_sequential_to()`** – Sprawdza, czy karta pasuje sekwencyjnie na inną kartę.
- **`__str__()`** – Zwraca wygląd karty jako tekst (z zakryciem lub nie).

---

### Plik `move.py` – Klasa `MoveManager`

- **`save_state(state)`** – Zapisuje aktualny stan gry (maksymalnie 3 ostatnie).
- **`undo()`** – Przywraca ostatni zapisany stan gry.
- **`get_current_state()`** – Zwraca aktualny (ostatni zapisany) stan.

---

### Plik `scores.txt`

- Zawiera listę wyników (liczba ruchów) zapisanych po zwycięstwie.

---

## Struktura plików projektu

```
├── card.py
├── board.py
├── move.py
├── game.py
├── scores.txt
├── requirements.txt
└── README.md
```

---

## Przykład gry w konsoli

```
Witaj w grze Pasjans!

Wybierz poziom trudności (easy/hard): easy

♥: --  ♦: --  ♣: --  ♠: --  

Kolumny:
1: 🂠 🂠 🂠 5♣
2: 🂠 🂠 Q♦
3: 🂠 J♠
...

Stos rezerwowy (24 kart): 🂠
Odrzucone: --

Ruchy: 0

Pasjans - Komendy:
  mv X Y N     - Przenieś N kart z kolumny X do kolumny Y
  draw         - Dobierz kartę/karty ze stosu rezerwowego
  waste N      - Przenieś dobraną kartę na kolumnę N
  found N      - Przenieś kartę z kolumny N na stos końcowy
  undo         - Cofnij ostatni ruch
  quit         - Zakończ grę
```
