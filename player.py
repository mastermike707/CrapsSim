from __future__ import annotations
from typing import TYPE_CHECKING

from bet import Bet

if TYPE_CHECKING:
    from table import Table


class Player:
    """
    Represents a player in the craps game.

    Attributes
    ----------
    bankroll : int
        The amount of money the player has.
    strategy : callable
        The betting strategy function the player uses.
    """
    def __init__(self, bankroll: int, strategy: callable, name: str | None = None):
        self.bankroll = bankroll
        self.strategy = strategy
        if name is None:
            self.name = strategy.__name__
        else:
            self.name = name

    def __str__(self) -> str:
        return self.name

    def make_bets(self, table: 'Table') -> None:
        """
        Makes bets on the table based on the player's strategy.

        Parameters
        ----------
        table : Table
            The table to place bets on.
        """
        bets = self.strategy(table)
        for bet in bets:
            table.add_bet(self, bet)

    def update_bankroll(self, amount: int) -> None:
        """
        Updates the player's bankroll by a given amount.

        Parameters
        ----------
        amount : int
            The amount to add or remove from the bankroll.
        """
        self.bankroll += amount