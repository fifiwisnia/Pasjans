class Card:
    """
    Reprezentuje pojedynczą kartę do gry w pasjansa.

    Atrybuty:
        rank (str): Ranga karty (np. 'A', '2', ..., 'K').
        suit (str): Kolor karty (np. '♥', '♦', '♣', '♠').
        face_up (bool): Czy karta jest odkryta (True) czy zakryta (False).
    """

    STANDARD_ORDER = ['A', '2', '3', '4', '5', '6', '7',
                      '8', '9', '10', 'J', 'Q', 'K']

    def __init__(self, rank, suit, face_up=False):
        """
        Inicjalizuje nową kartę.

        Args:
            rank (str): Ranga karty.
            suit (str): Kolor karty.
            face_up (bool): Czy karta ma być odkryta. Domyślnie False.
        """
        self.rank = rank
        self.suit = suit
        self.face_up = face_up

    def color(self):
        """
        Zwraca kolor karty jako 'red' lub 'black'.

        Returns:
            str: Kolor karty.
        """
        return 'red' if self.suit in ['♥', '♦'] else 'black'

    def is_one_lower_than(self, other):
        """
        Sprawdza, czy bieżąca karta jest o jeden niższa od innej karty
        i czy ma inny kolor (do sprawdzenia poprawności sekwencji w kolumnie).

        Args:
            other (Card): Inna karta do porównania.

        Returns:
            bool: True jeśli spełnia warunek, False w przeciwnym razie.
        """
        return (self.color() != other.color() and
                Card.STANDARD_ORDER.index(self.rank) - 1 == Card.STANDARD_ORDER.index(other.rank))

    def __str__(self):
        """
        Zwraca reprezentację tekstową karty.

        Returns:
            str: Ranga i kolor jeśli karta jest odkryta, w przeciwnym razie symbol zakrytej karty.
        """
        return self.rank + self.suit if self.face_up else '🂠'

    def is_sequential_to(self, other):
        """
        Sprawdza, czy bieżąca karta może być położona na inną
        w kolumnie (czy jest o jeden wyższa i ma inny kolor).

        Args:
            other (Card): Inna karta do porównania.

        Returns:
            bool: True jeśli karta spełnia warunki, False w przeciwnym razie.
        """
        if not self.face_up or not other.face_up:
            return False
        try:
            return (Card.STANDARD_ORDER.index(self.rank) + 1 == Card.STANDARD_ORDER.index(other.rank)
                    and self.color() != other.color())
        except ValueError:
            return False