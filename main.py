from player import Player
from simulation import Simulation
from bet import PassLineBet, DontPassBet
from table import Table

def pass_line_strategy(table: Table) -> list:
    """
    A simple betting strategy that only bets on the pass line.
    """
    if table.point is None:
        return [PassLineBet(10)]
    return []

if __name__ == "__main__":
    players = [Player(bankroll=1000, strategy=pass_line_strategy)]
    sim = Simulation(players, num_rounds=100)
    sim.run()
    stats = sim.get_stats()

    print("Simulation Results:")
    for player, bankroll in stats.items():
        print(f"{player}: Final Bankroll = {bankroll}")