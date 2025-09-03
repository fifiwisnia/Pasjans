import random
from card import Card

class Deck:
    """
    Reprezentuje standardową talię 52 kart do gry.

    Atrybuty:
        cards (list): Lista obiektów typu Card reprezentujących karty w talii.
    """

    def __init__(self):
        """
        Inicjalizuje nową talię kart i tasuje ją.
        """
        self.cards = self._create_deck()
        self.shuffle()

    def _create_deck(self):
        """
        Tworzy listę 52 kart w standardowej talii.

        Returns:
            list: Lista obiektów klasy Card.
        """
        suits = ['♥', '♦', '♠', '♣']
        values = ['A'] + [str(n) for n in range(2, 11)] + ['J', 'Q', 'K']
        return [Card(suit, value) for suit in suits for value in values]

    def shuffle(self):
        """
        Tasuje karty w talii w losowej kolejności.
        """
        random.shuffle(self.cards)

    def draw(self):
        """
        Dobiera jedną kartę z talii (usuwa z góry stosu).

        Returns:
            Card or None: Zwraca kartę lub None, jeśli talia jest pusta.
        """
        return self.cards.pop() if self.cards else None


# Przykładowe użycie klasy Deck
deck = Deck()       # Tworzy i tasuje nową talię
deck.name = 3       # To pole jest zbędne – linia testowa, może zostać usunięta
deck._create_deck   # Wywołanie metody bez nawiasów nie robi nic – linia testowa