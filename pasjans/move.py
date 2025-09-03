class MoveManager:
    """
    Zarządza historią ruchów gracza, umożliwiając cofanie do maksymalnie 3 ostatnich stanów planszy.
    
    Atrybuty:
        history (list): Lista przechowująca zapisane stany gry (np. kolumny, stosy, itd.).
    """

    def __init__(self):
        """
        Inicjalizuje pustą historię stanów gry.
        """
        self.history = []

    def save_state(self, state):
        """
        Zapisuje bieżący stan gry do historii.
        
        Parametry:
            state (any): Obiekt reprezentujący stan gry (zwykle głęboka kopia danych z planszy).
        """
        self.history.append(state)
        # Zachowuje tylko ostatnie 3 stany (maksymalnie)
        if len(self.history) > 3:
            self.history.pop(0)

    def undo(self):
        """
        Cofnięcie ostatniego ruchu — przywraca poprzedni stan gry.
        
        Zwraca:
            poprzedni stan gry lub None, jeśli historia jest pusta.
        """
        if not self.history:
            return None
        return self.history.pop()

    def get_current_state(self):
        """
        Zwraca bieżący (ostatni zapisany) stan gry, nie usuwając go z historii.
        
        Zwraca:
            ostatni stan gry lub None, jeśli historia jest pusta.
        """
        if self.history:
            return self.history[-1]
        return None