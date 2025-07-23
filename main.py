import numpy as np
from player import Player
from simulation import Simulation
from bet import PassLineBet, OddsBet, PlaceBet
from table import Table

def pass_line_strategy(table: Table) -> list:
    """
    A simple betting strategy that only bets on the pass line.
    """
    if table.point is None:
        # Place a pass line bet if no point is established
        return [PassLineBet(10)]
    else:
        # If a point is established, check if an odds bet can be placed
        # This strategy assumes the player wants to back their pass line bet
        pass_line_bets = [bet for player, bet in table.bets if isinstance(bet, PassLineBet) and player.name == pass_line_strategy.__name__]
        if pass_line_bets:
            # Check if an odds bet has already been placed for this point
            odds_bets = [bet for player, bet in table.bets if isinstance(bet, OddsBet) and bet.point == table.point and player.name == pass_line_strategy.__name__]
            if not odds_bets:
                return [OddsBet(20, table.point)]
    return []

def place_bet_strategy(table: Table) -> list:
    """
    A strategy that places bets on 4, 5, 6, 8, 9, and 10.
    """
    bets = []
    if table.point is not None:
        betList = []
        # Check if place bets have already been made
        place_bets_exist = any(isinstance(bet, PlaceBet) for player, bet in table.bets if player.name == place_bet_strategy.__name__)
        if not place_bets_exist:
            for number in [4, 5, 6, 8, 9, 10]:
                bets.append(PlaceBet(10, number))
    return bets

if __name__ == "__main__":
    NUM_SESSIONS = 10000
    ROUNDS_PER_SESSION = 100
    STARTING_BANKROLL = 1000

    player_template = Player(bankroll=STARTING_BANKROLL, strategy=place_bet_strategy)
    sim = Simulation(player_template, NUM_SESSIONS, ROUNDS_PER_SESSION)
    final_bankrolls, roll_counts, average_bet = sim.run()

    mean_bankroll = np.mean(final_bankrolls)
    std_dev = np.std(final_bankrolls)
    avg_net = mean_bankroll - STARTING_BANKROLL
    max_bankroll = np.max(final_bankrolls)
    min_bankroll = np.min(final_bankrolls)
    profitable_sessions = np.sum(np.array(final_bankrolls) > STARTING_BANKROLL) / NUM_SESSIONS * 100

    print("---- Monte Carlo Simulation Results ----")
    print(f"Strategy: {place_bet_strategy.__name__}")
    print(f"Sessions: {NUM_SESSIONS:,}")
    print(f"Rounds per Session: {ROUNDS_PER_SESSION}")
    print(f"Starting Bankroll: ${STARTING_BANKROLL:,.2f}")
    print("\n---- Key Statistics ----")
    print(f"Average Final Bankroll: ${mean_bankroll:,.2f}")
    print(f"Standard Deviation: ${std_dev:,.2f}")
    print(f"Average Net Gain/Loss: ${avg_net:,.2f}")
    print(f"Casino Points Rating: ${average_bet:,.2f}")
    print("\n---- Outcomes ----")
    print(f"Highest Bankroll: ${max_bankroll:,.2f}")
    print(f"Lowest Bankroll: ${min_bankroll:,.2f}")
    print(f"Profitable Sessions: {profitable_sessions:.2f}%")

    print("\n---- Dice Roll Distribution ----")
    total_rolls = sum(roll_counts.values())
    for roll, count in sorted(roll_counts.items()):
        percentage = (count / total_rolls) * 100 if total_rolls > 0 else 0
        print(f"Rolled {roll}: {count:,} times ({percentage:.2f}%)")