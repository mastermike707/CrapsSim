import numpy as np
from player import Player
from simulation import Simulation
from bet import PassLineBet, OddsBet, PlaceBet, DontPassBet, LayOddsBet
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
        pass_line_bets = [bet for _, bet in table.bets if isinstance(bet, PassLineBet)]
        if pass_line_bets:
            # Check if an odds bet has already been placed for this point
            odds_bets = [bet for _, bet in table.bets if isinstance(bet, OddsBet) and bet.point == table.point]
            if not odds_bets:
                return [OddsBet(20, table.point)]
    return []

def place_bet_no_edges_strategy(table: Table) -> list:
    """
    A strategy that places bets on 6, 8, and a Don't Pass bet.
    """
    bets = []
    if table.point is None:
        # Place a Don't Pass bet on the come-out roll
        bets.append(DontPassBet(30))
    else:
        # Place bets on 4, 5, 6, 8, 9, and 10
        place_bet_amounts = {6: 12, 8: 12}
        for number, amount in place_bet_amounts.items():
            # Check if a place bet for this number already exists
            place_bet_exists = any(isinstance(bet, PlaceBet) and bet.number == number for _, bet in table.bets)
            if not place_bet_exists:
                bets.append(PlaceBet(amount, number))
    return bets

def place_bet_strategy(table: Table) -> list:
    """
    A strategy that places bets on 4, 5, 6, 8, 9, and 10, and a Don't Pass bet.
    """
    bets = []
    if table.point is None:
        # Place a Don't Pass bet on the come-out roll
        bets.append(DontPassBet(50))
    else:
        # Back the Don't Pass bet with a Lay Odds bet
        dont_pass_bets = [bet for _, bet in table.bets if isinstance(bet, DontPassBet)]
        if dont_pass_bets:
            lay_odds_bets = [bet for _, bet in table.bets if isinstance(bet, LayOddsBet) and bet.point == table.point]
            if not lay_odds_bets:
                bets.append(LayOddsBet(20, table.point))

        # Place bets on 4, 5, 6, 8, 9, and 10
        place_bet_amounts = {4: 10, 5: 10, 6: 12, 8: 12, 9: 10, 10: 10}
        for number, amount in place_bet_amounts.items():
            # Check if a place bet for this number already exists
            place_bet_exists = any(isinstance(bet, PlaceBet) and bet.number == number for _, bet in table.bets)
            if not place_bet_exists:
                bets.append(PlaceBet(amount, number))
    return bets

if __name__ == "__main__":
    NUM_SESSIONS = 10000
    ROUNDS_PER_SESSION = 100
    STARTING_BANKROLL = 1000

    player_template = Player(bankroll=STARTING_BANKROLL, strategy=place_bet_no_edges_strategy)
    sim = Simulation(player_template, NUM_SESSIONS, ROUNDS_PER_SESSION)
    final_bankrolls, roll_counts, average_bet, bankruptcies, average_bankruptcy_session = sim.run()

    mean_bankroll = np.mean(final_bankrolls)
    std_dev = np.std(final_bankrolls)
    avg_net = mean_bankroll - STARTING_BANKROLL
    max_bankroll = np.max(final_bankrolls)
    min_bankroll = np.min(final_bankrolls)
    profitable_sessions_bankrolls = [b for b in final_bankrolls if b > STARTING_BANKROLL]
    profitable_sessions = len(profitable_sessions_bankrolls) / NUM_SESSIONS * 100
    average_profit = np.mean([b - STARTING_BANKROLL for b in profitable_sessions_bankrolls]) if profitable_sessions_bankrolls else 0

    print("---- Monte Carlo Simulation Results ----")
    print(f"Strategy: {player_template.strategy.__name__}")
    print(f"Sessions: {NUM_SESSIONS:,}")
    print(f"Rounds per Session: {ROUNDS_PER_SESSION}")
    print(f"Starting Bankroll: ${STARTING_BANKROLL:,.2f}")
    print("\n---- Key Statistics ----")
    print(f"Average Final Bankroll: ${mean_bankroll:,.2f}")
    print(f"Standard Deviation: ${std_dev:,.2f}")
    print(f"Average Net Gain/Loss: ${avg_net:,.2f}")
    print(f"Average Bet (casino points): ${average_bet:,.2f}")
    print(f"Casino Points per hour (80 rolls): ${average_bet*80:,.2f}")
    print("\n---- Outcomes ----")
    print(f"Highest Bankroll: ${max_bankroll:,.2f}")
    print(f"Lowest Bankroll: ${min_bankroll:,.2f}")
    print(f"Profitable Sessions: {profitable_sessions:.2f}%")
    print(f"Bankruptcies: {bankruptcies:,} ({(bankruptcies / NUM_SESSIONS) * 100:.2f}%)")
    print(f"Average Profitable Session Gain: ${average_profit:,.2f}")
    print(f"Average Sessions Before Bankruptcy: {average_bankruptcy_session:,.2f}")

    print("\n---- Dice Roll Distribution ----")
    total_rolls = sum(roll_counts.values())
    for roll, count in sorted(roll_counts.items()):
        percentage = (count / total_rolls) * 100 if total_rolls > 0 else 0
        print(f"Rolled {roll}: {count:,} times ({percentage:.2f}%)")