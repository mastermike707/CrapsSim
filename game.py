from table import Table
from dice import Dice

class CrapsGame:
    """
    Manages a single round of craps, from the come-out roll until the shooter sevens out.
    """
    def __init__(self, table: Table, dice: Dice):
        """
        Initializes the CrapsGame with a Table and Dice object.

        Args:
            table (Table): The craps table, containing players and bets.
            dice (Dice): The dice to be rolled.
        """
        self.table = table
        self.dice = dice

    def play_round(self):
        """
        Simulates one full round of craps for a single shooter.
        The round continues until the shooter rolls a 7 ('seven out') after a point has been established.
        """
        # Come-out roll phase
        self.table.point = None
        for player in self.table.players:
            player.make_bets(self.table)

        roll = self.dice.roll()
        self.table.resolve_bets(roll)

        if roll in (7, 11):
            return  # Round over, natural win
        if roll in (2, 3, 12):
            return  # Round over, craps

        self.table.point = roll

        # Point phase
        while True:
            for player in self.table.players:
                player.make_bets(self.table)

            roll = self.dice.roll()
            self.table.resolve_bets(roll)

            if roll == 7 or roll == self.table.point:
                break