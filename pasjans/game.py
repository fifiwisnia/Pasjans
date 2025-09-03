# Importy standardowych bibliotek
import os      # Do czyszczenia ekranu konsoli
import sys     # (niewykorzystywane, można usunąć)
import time    # Do pauzy między komunikatami

# Importy własnych modułów
from board import Board              # Główna logika gry (plansza, ruchy, warunki zwycięstwa)
from move import MoveManager        # Obsługa cofania ruchów
from colorama import init, Fore, Style  # Kolorowanie tekstu w konsoli

# Inicjalizacja colorama (automatyczne resetowanie kolorów)
init(autoreset=True)

# Funkcja czyszcząca ekran (Windows lub Unix)
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Funkcja wyświetlająca dostępne komendy dla gracza
def print_menu():
    print("Pasjans - Komendy:")
    print("  mv X Y N     - Przenieś N kart z kolumny X do kolumny Y")
    print("  draw         - Dobierz kartę/karty ze stosu rezerwowego")
    print("  waste        - Przenieś dobraną kartę na wybraną kolumnę")
    print("  found X      - Przenieś kartę z kolumny X na stos końcowy")
    print("  undo         - Cofnij ostatni ruch")
    print("  quit         - Zakończ grę")
    print("  help         - Pokaż komendy")

# Główna funkcja uruchamiająca grę
def main():
    clear_screen()
    print("Witaj w grze Pasjans!\n")

    # Wybór poziomu trudności
    difficulty = input("Wybierz poziom trudności (easy/hard): ").strip().lower()
    if difficulty not in ("easy", "hard"):
        print("Niepoprawny poziom. Ustawiono domyślnie: easy.")
        difficulty = "easy"

    board = Board(difficulty=difficulty)       # Utworzenie planszy z kartami
    move_manager = MoveManager()               # Utworzenie menadżera ruchów do cofania

    while True:
        clear_screen()
        board.display()                        # Wyświetlenie stanu gry
        print_menu()

        command = input("\nPodaj komendę: ").strip().lower()   # Odczyt komendy gracza

        # Ruch kart między kolumnami
        if command.startswith("mv"):
            try:
                _, from_col, to_col, num = command.split()
                move_manager.save_state(board.get_state())     # Zapis stanu do cofania
                success, message = board.move_column_to_column(int(from_col), int(to_col), int(num))
                if not success:
                    print(message)
                    move_manager.undo(board)  # Jeśli błąd, przywróć poprzedni stan
            except Exception as e:
                print("Błąd w komendzie 'mv':", e)
                input("Naciśnij Enter...")

        # Dobranie karty/kart ze stosu
        elif command == "draw":
            move_manager.save_state(board.get_state())
            board.draw_from_stock(difficulty)

        # Przeniesienie karty ze stosu odrzuconych na kolumnę
        elif command.startswith("waste"):
            try:
                _, to_col = command.split()
                move_manager.save_state(board.get_state())
                success, message = board.move_waste_to_column(int(to_col))
                if not success:
                    print(message)
                    move_manager.undo(board)
            except Exception as e:
                print("Błąd w komendzie 'waste':", e)
                input("Naciśnij Enter...")

        # Przeniesienie karty z kolumny do stosu końcowego
        elif command.startswith("found"):
            try:
                _, col = command.split()
                col = int(col)
                move_manager.save_state(board.get_state())
                success, msg = board.move_to_foundation(col)
                if not success:
                    print(msg)
                    move_manager.undo(board)
            except Exception as e:
                print("Błąd w komendzie 'found':", e)
                input("Naciśnij Enter...")

        # Cofnięcie ruchu (do 3 ostatnich możliwych)
        elif command == "undo":
            prev_state = move_manager.undo()
            if prev_state:
                board.set_state(prev_state)
                board.move_count -= 1  # Cofamy licznik ruchów
            else:
                print("Nie można cofnąć więcej niż 3 ostatnich ruchów.")
                input("Naciśnij Enter...")

        # Wyjście z gry
        elif command == "quit":
            print("Dziękujemy za grę!")
            break

        # Pomoc
        elif command == "help":
            print_menu()

        # Nieznana komenda
        else:
            print("Nieznana komenda.")
            time.sleep(1)

        # Sprawdzenie warunku zwycięstwa
        if board.is_won():
            clear_screen()
            board.display()
            print("\n🎉 Gratulacje! Wygrałeś!")
            print(f"Twój wynik: {board.move_count} ruchów")

            # Zapis wyniku do pliku tekstowego
            try:
                with open("scores.txt", "a") as f:
                    f.write(f"{board.move_count}\n")
            except Exception as e:
                print("Błąd zapisu do pliku wyników:", e)

            # Wyświetlenie najlepszych wyników
            try:
                with open("scores.txt") as f:
                    scores = sorted([int(line.strip()) for line in f if line.strip().isdigit()])
                    print("\n🏆 Najlepsze wyniki:")
                    for i, score in enumerate(scores[:5], 1):
                        print(f"{i}. {score} ruchów")
            except FileNotFoundError:
                print("Brak wyników.")

            break

# Funkcja pomocnicza (obecnie niewykorzystywana)
# Można używać do ręcznego zapisywania wyniku, ale gra robi to automatycznie
def save_score(moves):
    with open("scores.txt", "a") as f:
        f.write(f"{moves}\n")

# Uruchomienie gry
if __name__ == "__main__":
    main()
