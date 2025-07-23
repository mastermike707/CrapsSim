import random

class Dice:
    """
    Represents a pair of six-sided dice.
    """
    def roll(self):
        """
        Simulates rolling two six-sided dice and returns their sum.
        """
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        return die1 + die2