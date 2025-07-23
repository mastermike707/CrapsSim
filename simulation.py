from player import Player
from game import CrapsGame
from table import Table
from dice import Dice
from typing import List

class Simulation:
    """
    Runs the craps simulation for a specified number of rounds.
    """
    def __init__(self, players: List[Player], num_rounds: int):
        """
        Initialize with a list of Player objects and the number of rounds to simulate.

        Args:
            players (List[Player]): A list of players in the game.
            num_rounds (int): The number of rounds to simulate.
        """
        self.players = players
        self.num_rounds = num_rounds
        self.table = Table(self.players)
        self.dice = Dice()
        self.game = CrapsGame(self.table, self.dice)

    def run(self) -> None:
        """
        Run a loop for self.num_rounds.
        In each iteration, create a new CrapsGame and call play_round().
        """
        for _ in range(self.num_rounds):
            game = CrapsGame(self.table, self.dice)
            game.play_round()

    def get_stats(self) -> dict[str, int]:
        """
        This method should collect and return statistics about the simulation.
        For now, create a dictionary where the keys are player string
        representations (str(player)) and the values are their final bankroll.
        Return this dictionary.
        """
        stats = {}
        for player in self.table.players:
            stats[str(player)] = player.bankroll
        return stats