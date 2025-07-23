from typing import List, Tuple
from player import Player
from bet import Bet, PlaceBet

class Table:
    """
    Manages the game state, players, and bets for a craps game.
    """
    def __init__(self, players: List[Player]):
        """
        Initializes the Table with a list of players.

        Args:
            players: A list of Player objects at the table.
        """
        self.players = players
        self.point: int | None = None
        self.bets: List[Tuple[Player, Bet]] = []

    def add_bet(self, player: Player, bet: Bet) -> None:
        """
        Adds a bet to the table for a specific player.

        Args:
            player: The Player making the bet.
            bet: The Bet being placed.
        """
        self.bets.append((player, bet))

    def resolve_bets(self, roll: int) -> None:
        """
        Resolves all active bets based on the outcome of a dice roll.

        Args:
            roll: The sum of the dice roll.
        """
        active_bets = []
        for player, bet in self.bets:
            status = bet.check(roll, self.point)
            if status == 'win':
                winnings = bet.amount * bet.payout
                player.update_bankroll(winnings)
            elif status == 'loss':
                player.update_bankroll(-bet.amount)
            else:
                active_bets.append((player, bet))
        self.bets = active_bets