# Craps Monte Carlo Simulator Architecture (Revised)

This document outlines a revised, more detailed architecture for a Craps Monte Carlo simulator in Python. This design accommodates complex betting strategies, multiple players, and detailed statistical analysis, addressing the need to simulate all possible bets and their payouts.

## Project Structure

The project will be organized into the following files:

```
CrapsSim/
├── dice.py
├── bet.py
├── player.py
├── table.py
├── game.py
├── simulation.py
└── main.py
```

## Component Diagram

The following diagram illustrates the relationships between the components. The `CrapsGame` orchestrates the game by using the `Table`, which in turn manages `Players` and their `Bets`.

```mermaid
graph TD
    subgraph Simulation
        main[main.py] --> sim[simulation.py]
    end

    subgraph Game Logic
        sim --> game[game.py]
        game --> table[table.py]
        table --> player[player.py]
        table --> dice[dice.py]
        player --> bet[bet.py]
    end

    subgraph Core Components
        bet
        dice
    end
```

## Component Descriptions

### `dice.py`

Remains a simple, focused module for simulating dice rolls.

*   **`Dice` class**:
    *   `roll()`: Simulates rolling two six-sided dice and returns their sum.

### `bet.py`

This new module defines the structure for all possible bets in Craps. It will use a base class and concrete implementations for each bet type.

*   **`Bet` (Abstract Base Class)**:
    *   `__init__(self, amount)`: Initializes the bet with a wager amount.
    *   `check(self, roll, point)`: Checks the outcome of the bet based on the dice roll and the current point. Returns 'win', 'loss', or 'push'.
    *   `payout`: A property that returns the payout ratio for the bet (e.g., 1 for 1:1, 1.5 for 3:2).

*   **Concrete Bet Classes** (e.g., `PassLineBet`, `DontPassBet`, `ComeBet`, `FieldBet`, `Place6Bet`, etc.):
    *   Each class will inherit from `Bet` and implement the `check` logic and `payout` specific to that bet.

### `player.py`

This module defines a `Player` who has a bankroll and a betting strategy.

*   **`Player` class**:
    *   `__init__(self, bankroll, strategy)`: Initializes the player with a starting `bankroll` and a `strategy` function/object.
    *   `strategy(table_state)`: A function passed during initialization that decides which bets to make based on the current state of the table (e.g., point is on/off, current roll, etc.).
    *   `make_bets(self, table)`: Executes the player's strategy to place bets on the table.
    *   `update_bankroll(self, amount)`: Adjusts the player's bankroll after wins or losses.

### `table.py`

The `Table` is the central hub of the game, managing state, players, and bets.

*   **`Table` class**:
    *   `__init__(self, players)`: Initializes with a list of `Player` objects.
    *   `point`: The current point number (None if the come-out roll is next).
    *   `add_bet(self, player, bet)`: Allows a player to place a bet on the table.
    *   `resolve_bets(self, roll)`: After a dice roll, iterates through all active bets, checks their status, pays out winnings, and removes losing bets.

### `game.py`

The `CrapsGame` class now orchestrates a full round of craps (one shooter's turn).

*   **`CrapsGame` class**:
    *   `__init__(self, table)`: Initializes with a `Table` object.
    *   `play_round()`: Simulates a shooter's turn. It manages the come-out and point phases, gets bets from players via the `Table`, simulates dice rolls, and uses the `Table` to resolve bets until the shooter "sevens out."

### `simulation.py`

The `Simulation` class runs the simulation with the new, more complex components.

*   **`Simulation` class**:
    *   `__init__(self, players, num_rounds)`: Initializes with a list of configured `Player` objects and the number of rounds to simulate.
    *   `run()`: Sets up the `Table` and `CrapsGame`, then runs `play_round` for the specified number of rounds.
    *   `get_stats()`: Collects and returns detailed statistics, such as player bankroll evolution over time, win/loss rates for specific bets, and overall house edge observed.

### `main.py`

The entry point for setting up and running a simulation.

*   **Responsibilities**:
    *   Define player configurations (starting bankrolls and strategies).
    *   Instantiate `Player` objects.
    *   Instantiate the `Simulation` class with the players and number of rounds.
    *   Run the simulation and print the detailed statistical results.