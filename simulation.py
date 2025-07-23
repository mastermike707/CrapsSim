from copy import deepcopy
from player import Player
from game import CrapsGame
from table import Table
from dice import Dice
from typing import List


class Simulation:
    """
    Runs a Monte Carlo simulation for a single player strategy in Craps.
    """
    def __init__(self, player_template: Player, num_sessions: int, rounds_per_session: int):
        """
        Initializes the simulation parameters.

        Args:
            player_template (Player): A player object to be used as a template for each session.
            num_sessions (int): The number of independent simulation sessions to run.
            rounds_per_session (int): The number of Craps rounds to play in each session.
        """
        self.player_template = player_template
        self.num_sessions = num_sessions
        self.rounds_per_session = rounds_per_session

    def run(self) -> List[int]:
        """
        Executes the Monte Carlo simulation.

        Returns:
            List[int]: A list containing the final bankroll of the player from each session.
        """
        final_bankrolls = []
        for _ in range(self.num_sessions):
            session_player = deepcopy(self.player_template)
            dice = Dice()
            table = Table([session_player])
            game = CrapsGame(table, dice)
            for _ in range(self.rounds_per_session):
                game.play_round()
            final_bankrolls.append(session_player.bankroll)
        return final_bankrolls