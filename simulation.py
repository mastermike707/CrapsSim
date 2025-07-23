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
        self.total_roll_counts = {i: 0 for i in range(2, 13)}

    def run(self) -> (List[int], dict, float, int, float):
        """
        Executes the Monte Carlo simulation.

        Returns:
            (List[int], dict, float, int, float): A tuple containing:
                - A list of the final bankroll of the player from each session.
                - A dictionary of the total roll counts.
                - The average bet amount per roll.
                - The number of bankruptcies.
                - The average session number of bankruptcy.
        """
        final_bankrolls = []
        total_wagered = 0
        total_rolls = 0
        bankruptcies = 0
        total_bankruptcy_session = 0

        for i in range(self.num_sessions):
            session_player = deepcopy(self.player_template)
            dice = Dice()
            table = Table([session_player])
            game = CrapsGame(table, dice)
            for _ in range(self.rounds_per_session):
                if session_player.bankrupt:
                    break
                total_wagered += game.play_round() # Start the round
                total_rolls += 1
                while game.round_in_progress:
                    if session_player.bankrupt:
                        break
                    total_wagered += game.play_round()
                    total_rolls += 1
            final_bankrolls.append(session_player.bankroll)
            if session_player.bankrupt:
                bankruptcies += 1
                total_bankruptcy_session += (i + 1)
            
            session_counts = dice.get_roll_counts()
            for roll, count in session_counts.items():
                self.total_roll_counts[roll] += count
        
        average_bet = total_wagered / total_rolls if total_rolls > 0 else 0
        average_bankruptcy_session = total_bankruptcy_session / bankruptcies if bankruptcies > 0 else 0
        return final_bankrolls, self.total_roll_counts, average_bet, bankruptcies, average_bankruptcy_session