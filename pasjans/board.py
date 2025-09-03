from colorama import init, Fore, Style
init(autoreset=True)  # Automatycznie resetuje kolor tekstu po jego użyciu

from card import Card  # Klasa reprezentująca pojedynczą kartę (z osobnego modułu)
import random  # Do tasowania talii
import copy  # Do głębokiego kopiowania stanu planszy

class Board:
    """
    Klasa reprezentująca planszę gry Pasjans.
    Zawiera wszystkie dane gry: kolumny, stosy końcowe (fundacje), stos rezerwowy i odrzucone karty.
    """

    suits = ['♥', '♦', '♣', '♠']  # Cztery kolory kart
    values = ['A'] + [str(n) for n in range(2, 11)] + ['J', 'Q', 'K']  # Wszystkie rangi kart

    def __init__(self, difficulty="easy"):
        """
        Inicjalizuje planszę, ustawia kolumny, stosy końcowe, talię oraz liczbę ruchów.
        """
        self.columns = [[] for _ in range(7)]  # 7 kolumn kart
        self.foundations = {suit: [] for suit in self.suits}  # 4 stosy końcowe po jednym na kolor
        self.stock = []  # Talia do dobierania
        self.waste = []  # Stos odrzuconych kart
        self.setup()  # Rozstawienie początkowe
        self.move_count = 0  # Licznik ruchów

    def setup(self):
        """
        Przygotowuje talię i rozkłada karty do kolumn na początku gry.
        """
        deck = [Card(value, suit) for suit in self.suits for value in self.values]
        random.shuffle(deck)

        for i in range(7):
            for j in range(i + 1):
                card = deck.pop(0)
                card.face_up = (j == i)  # Ostatnia karta w kolumnie jest odkryta
                self.columns[i].append(card)

        self.stock = deck  # Reszta kart trafia na stos rezerwowy

    def draw_card(self, easy=True):
        """
        Dobiera kartę/karty ze stosu rezerwowego na stos odrzuconych.
        W trybie łatwym: 1 karta, w trudnym: do 3.
        """
        if easy:
            if self.stock:
                self.waste.append(self.stock.pop(0))
            else:
                self.stock = self.waste[::-1]
                self.waste = []
        else:
            if self.stock:
                draw = [self.stock.pop(0) for _ in range(min(3, len(self.stock)))]
                self.waste.extend(draw[::-1])
            else:
                self.stock = self.waste[::-1]
                self.waste = []

    def get_state(self):
        """
        Zwraca głęboką kopię stanu planszy (do cofania ruchów).
        """
        return copy.deepcopy((self.columns, self.foundations, self.stock, self.waste))

    def set_state(self, state):
        """
        Ustawia stan planszy na podstawie podanego stanu (np. cofnięcie ruchu).
        """
        self.columns, self.foundations, self.stock, self.waste = copy.deepcopy(state)

    def display(self):
        """
        Wyświetla aktualny stan gry w konsoli: stosy końcowe, kolumny, stosy oraz licznik ruchów.
        """
        print("\nStosy końcowe:")
        for suit, stack in self.foundations.items():
            top = stack[-1] if stack else "--"
            print(f"{suit}: {top}", end="  ")
        print("\n\nKolumny:")
        for i, col in enumerate(self.columns):
            print(f"{i+1}: ", end="")
            for card in col:
                if not card.face_up:
                    print("🂠", end=" ")  # Zakryta karta
                else:
                    if card.color() == 'red':
                        print(f"{Fore.RED}{card}{Style.RESET_ALL}", end=" ")
                    else:
                        print(f"{card}", end=" ")
            print()
        print(f"\nStos rezerwowy ({len(self.stock)} kart): ", end="")
        print("🂠" if self.stock else "--")
        print("Odrzucone: ", end="")
        if self.waste:
            card = self.waste[-1]
            color = "\033[91m" if card.color() == 'red' else "\033[0m"
            print(f"{color}{card}\033[0m")
        else:
            print("--")
        print(f"\nRuchy: {self.move_count}")

    def move_column_to_column(self, from_col, to_col, num_cards):
        """
        Przenosi zestaw odkrytych kart z jednej kolumny do drugiej.
        Sprawdza poprawność sekwencji i wykonuje ruch.
        """
        from_col -= 1
        to_col -= 1
        if from_col < 0 or to_col < 0 or from_col >= 7 or to_col >= 7:
            return False, "Nieprawidłowy numer kolumny."

        if len(self.columns[from_col]) < num_cards:
            return False, "Za mało kart do przeniesienia."

        cards_to_move = self.columns[from_col][-num_cards:]

        if any(not card.face_up for card in cards_to_move):
            return False, "Można przenosić tylko odkryte karty."

        for i in range(len(cards_to_move) - 1):
            upper = cards_to_move[i]
            lower = cards_to_move[i + 1]
            if not (upper.is_one_lower_than(lower) and upper.color() != lower.color()):
                return False, "Sekwencja niepoprawna."

        if not self.columns[to_col]:
            if cards_to_move[0].rank != 'K':
                return False, "Na pustą kolumnę można przenieść tylko króla."
        else:
            top_card = self.columns[to_col][-1]
            if not (top_card.is_one_lower_than(cards_to_move[0]) and top_card.color() != cards_to_move[0].color()):
                return False, "Nie można przenieść tej karty."

        self.columns[to_col].extend(cards_to_move)
        self.columns[from_col] = self.columns[from_col][:-num_cards]

        if self.columns[from_col]:
            self.columns[from_col][-1].face_up = True
        self.move_count += 1

        return True, "Ruch wykonany."

    def move_waste_to_column(self, to_col):
        """
        Przenosi ostatnią kartę ze stosu odrzuconych do wskazanej kolumny, jeśli ruch jest dozwolony.
        """
        to_col -= 1
        if not self.waste:
            return False, "Brak kart do przeniesienia ze stosu odrzuconych."

        card = self.waste[-1]

        if not self.columns[to_col]:
            if card.rank != 'K':
                return False, "Na pustą kolumnę można przenieść tylko króla."
        else:
            top_card = self.columns[to_col][-1]
            if not card.is_sequential_to(top_card):
                return False, "Nie można przenieść tej karty."

        self.columns[to_col].append(self.waste.pop())
        self.move_count += 1
        return True, "Karta przeniesiona."

    def draw_from_stock(self, difficulty='easy'):
        """
        Dobiera kartę lub karty z talii rezerwowej w zależności od poziomu trudności.
        Jeśli stos jest pusty, odwraca i przetasowuje karty ze stosu odrzuconych.
        """
        draw_count = 1 if difficulty == 'easy' else 3

        if not self.stock:
            if not self.waste:
                print("Nie ma już kart do dobierania!")
                return
            self.stock = self.waste[::-1]
            random.shuffle(self.stock)
            for card in self.stock:
                card.face_up = False
            self.waste = []
            print("Przetasowano stos rezerwowy.")
            return

        for _ in range(min(draw_count, len(self.stock))):
            card = self.stock.pop()
            card.face_up = True
            self.waste.append(card)

        if not self.stock and not self.waste:
            print("Nie ma już kart do dobierania!")
        self.move_count += 1

    def move_to_foundation(self, col_index):
        """
        Przenosi odkrytą kartę z kolumny do odpowiedniego stosu końcowego (jeśli dozwolone).
        """
        col_index -= 1
        if col_index < 0 or col_index >= len(self.columns):
            return False, "Nieprawidłowa kolumna."

        if not self.columns[col_index]:
            return False, "Kolumna jest pusta."

        card = self.columns[col_index][-1]
        if not card.face_up:
            return False, "Karta nie jest odkryta."

        foundation = self.foundations[card.suit]
        expected_rank = Card.STANDARD_ORDER[len(foundation)]

        if card.rank == expected_rank:
            self.foundations[card.suit].append(self.columns[col_index].pop())
            if self.columns[col_index]:
                self.columns[col_index][-1].face_up = True
            self.move_count += 1
            return True, "Przeniesiono kartę do stosu końcowego."
        else:
            return False, "Nie można przenieść tej karty do stosu końcowego."

    def is_won(self):
        """
        Sprawdza, czy gra została wygrana (wszystkie stosy końcowe mają po 13 kart).
        """
        return all(len(stack) == 13 for stack in self.foundations.values())