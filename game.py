from table import Table
from dice import Dice

class CrapsGame:
    """
    Manages a single round of craps, from the come-out roll until the shooter sevens out.
    This class is stateful and progresses one roll at a time.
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
        self._round_in_progress = False

    @property
    def round_in_progress(self) -> bool:
        """Returns True if a round is currently in progress."""
        return self._round_in_progress

    def play_round(self) -> int:
        """
        Plays one roll of the dice and manages the game state.
        If a round is not in progress, it starts a new one with a come-out roll.

        Returns:
            int: The total amount wagered on the roll.
        """
        if not self._round_in_progress:
            # Start of a new round: Come-out roll phase
            self.table.point = None
            for player in self.table.players:
                player.make_bets(self.table)
            self._round_in_progress = True

        total_wagered = sum(bet.amount for _, bet in self.table.bets)

        roll = self.dice.roll()
        self.table.resolve_bets(roll)

        if self.table.point is None:  # We are in the come-out phase
            if roll in (7, 11):
                self._round_in_progress = False  # Round over, natural win
            elif roll in (2, 3, 12):
                self._round_in_progress = False  # Round over, craps
            else:
                self.table.point = roll
                # Point is established, get point-phase bets (like odds)
                for player in self.table.players:
                    player.make_bets(self.table)
        else:  # We are in the point phase
            if roll == 7:
                self._round_in_progress = False  # Round over
            elif roll == self.table.point:
                self._round_in_progress = False
        
        return total_wagered