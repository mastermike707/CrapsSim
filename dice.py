import random

class Dice:
    """
    Represents a pair of six-sided dice.
    """
    def __init__(self):
        self.roll_counts = {i: 0 for i in range(2, 13)}

    def roll(self):
        """
        Simulates rolling two six-sided dice and returns their sum.
        """
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        self.roll_counts[total] += 1
        return total

    def get_roll_counts(self):
        return self.roll_counts