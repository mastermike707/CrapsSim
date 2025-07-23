from abc import ABC, abstractmethod

class Bet(ABC):
    """
    Abstract base class for a craps bet.
    """
    def __init__(self, amount: int):
        if amount <= 0:
            raise ValueError("Bet amount must be positive.")
        self.amount = amount

    @abstractmethod
    def check(self, roll: int, point: int | None) -> str | None:
        """
        Checks the outcome of the bet based on the dice roll and the current point.

        Args:
            roll: The sum of the dice roll.
            point: The current point value. None if it's a come-out roll.

        Returns:
            'win', 'loss', or None if the bet is still active.
        """
        pass

    @property
    @abstractmethod
    def payout(self) -> float:
        """
        The payout ratio for the bet (e.g., 1 for 1:1).
        """
        pass

class PassLineBet(Bet):
    """
    Represents a Pass Line bet.
    """
    def check(self, roll: int, point: int | None) -> str | None:
        if point is None:  # Come-out roll
            if roll in (7, 11):
                return 'win'
            if roll in (2, 3, 12):
                return 'loss'
        else:  # Point is established
            if roll == point:
                return 'win'
            if roll == 7:
                return 'loss'
        return None # Bet is still active

    @property
    def payout(self) -> float:
        return 1.0

class DontPassBet(Bet):
    """
    Represents a Don't Pass bet.
    """
    def check(self, roll: int, point: int | None) -> str | None:
        if point is None:  # Come-out roll
            if roll in (2, 3):
                return 'win'
            if roll == 12:
                return 'push'
            if roll in (7, 11):
                return 'loss'
        else:  # Point is established
            if roll == 7:
                return 'win'
            if roll == point:
                return 'loss'
        return None # Bet is still active

    @property
    def payout(self) -> float:
        return 1.0