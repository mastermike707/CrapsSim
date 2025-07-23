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

class PlaceBet(Bet):
    """
    Represents a Place bet on a specific number.
    """
    def __init__(self, amount: int, number: int):
        super().__init__(amount)
        if number not in (4, 5, 6, 8, 9, 10):
            raise ValueError("Invalid number for Place bet.")
        self.number = number

    def check(self, roll: int, point: int | None) -> str | None:
        if point is None: # Place bets are off on the come-out roll
            return None
        if roll == self.number:
            return 'win'
        if roll == 7:
            return 'loss'
        return None

    @property
    def payout(self) -> float:
        if self.number in (4, 10):
            return 1.8  # 9:5
        if self.number in (5, 9):
            return 1.4  # 7:5
        if self.number in (6, 8):
            return 7/6  # 7:6
        return 0.0

class OddsBet(Bet):
    """
    Represents an Odds bet, taken behind a Pass Line bet.
    """
    def __init__(self, amount: int, point: int):
        super().__init__(amount)
        if point not in (4, 5, 6, 8, 9, 10):
            raise ValueError("Invalid point for Odds bet.")
        self.point = point

    def check(self, roll: int, point: int | None) -> str | None:
        if roll == self.point:
            return 'win'
        if roll == 7:
            return 'loss'
        return None

    @property
    def payout(self) -> float:
        if self.point in (4, 10):
            return 2.0
        if self.point in (5, 9):
            return 1.5
        if self.point in (6, 8):
            return 1.2  # 6:5
        return 0.0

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

class LayOddsBet(Bet):
    """
    Represents a Lay Odds bet, taken behind a Don't Pass bet.
    """
    def __init__(self, amount: int, point: int):
        super().__init__(amount)
        if point not in (4, 5, 6, 8, 9, 10):
            raise ValueError("Invalid point for Lay Odds bet.")
        self.point = point

    def check(self, roll: int, point: int | None) -> str | None:
        if roll == 7:
            return 'win'
        if roll == self.point:
            return 'loss'
        return None

    @property
    def payout(self) -> float:
        if self.point in (4, 10):
            return 0.5  # 1:2
        if self.point in (5, 9):
            return 2/3  # 2:3
        if self.point in (6, 8):
            return 5/6  # 5:6
        return 0.0