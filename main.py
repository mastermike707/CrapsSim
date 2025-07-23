import numpy as np
from player import Player
from simulation import Simulation
from bet import PassLineBet
from table import Table

def pass_line_strategy(table: Table) -> list:
    """
    A simple betting strategy that only bets on the pass line.
    """
    if table.point is None:
        return [PassLineBet(10)]
    return []

if __name__ == "__main__":
    NUM_SESSIONS = 10000
    ROUNDS_PER_SESSION = 100
    STARTING_BANKROLL = 1000

    player_template = Player(bankroll=STARTING_BANKROLL, strategy=pass_line_strategy)
    sim = Simulation(player_template, NUM_SESSIONS, ROUNDS_PER_SESSION)
    final_bankrolls = sim.run()

    mean_bankroll = np.mean(final_bankrolls)
    std_dev = np.std(final_bankrolls)
    avg_net = mean_bankroll - STARTING_BANKROLL
    max_bankroll = np.max(final_bankrolls)
    min_bankroll = np.min(final_bankrolls)
    profitable_sessions = np.sum(np.array(final_bankrolls) > STARTING_BANKROLL) / NUM_SESSIONS * 100

    print("---- Monte Carlo Simulation Results ----")
    print(f"Strategy: {pass_line_strategy.__name__}")
    print(f"Sessions: {NUM_SESSIONS:,}")
    print(f"Rounds per Session: {ROUNDS_PER_SESSION}")
    print(f"Starting Bankroll: ${STARTING_BANKROLL:,.2f}")
    print("\n---- Key Statistics ----")
    print(f"Average Final Bankroll: ${mean_bankroll:,.2f}")
    print(f"Standard Deviation: ${std_dev:,.2f}")
    print(f"Average Net Gain/Loss: ${avg_net:,.2f}")
    print("\n---- Outcomes ----")
    print(f"Highest Bankroll: ${max_bankroll:,.2f}")
    print(f"Lowest Bankroll: ${min_bankroll:,.2f}")
    print(f"Profitable Sessions: {profitable_sessions:.2f}%")