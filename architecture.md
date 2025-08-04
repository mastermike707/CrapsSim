# Craps Monte Carlo Simulator Architecture

This document outlines the architecture for the Craps Monte Carlo simulator in Python. This design accommodates complex betting strategies and detailed statistical analysis.

## Project Structure

The project is organized into the following files:

```
CrapsSim/
├── .gitignore
├── architecture.md
├── bet.py
├── dice.py
├── game.py
├── main.py
├── player.py
├── simulation.py
└── table.py
```

## Component Diagram

The following diagram illustrates the relationships between the components.

```mermaid
graph TD
    subgraph "Application"
        main[main.py]
    end

    subgraph "Simulation"
        simulation[simulation.py]
    end

    subgraph "Game"
        game[game.py]
        table[table.py]
        player[player.py]
        dice[dice.py]
        bet[bet.py]
    end

    main --> simulation
    simulation --> game
    simulation --> player
    game --> table
    game --> dice
    table --> player
    table --> bet
    player --> bet
```

## Component Descriptions

### `main.py`
The entry point for the application. It defines player strategies, configures simulation parameters (number of sessions, rounds per session, starting bankroll), instantiates the `Simulation` object, runs the simulation, and prints detailed statistical results.

### `simulation.py`
Contains the `Simulation` class, which orchestrates the Monte Carlo simulation. It runs a specified number of sessions, each with a fresh `Player`, `Table`, `Dice`, and `CrapsGame`. It aggregates results across all sessions, calculating final bankrolls, roll distributions, and bankruptcy rates.

### `game.py`
Defines the `CrapsGame` class, which manages the logic for a single round of craps (a shooter's turn). It is a stateful object that handles the come-out and point phases. It coordinates with the `Table` to place bets, rolls the `Dice`, and determines when a round ends (either by a win, a loss, or a seven-out).

### `table.py`
The `Table` class acts as the central hub for a single game round. It manages the game state, including the current `point`, the list of `Player` objects, and all active `Bet` instances. Its primary responsibilities are to add bets from players and to resolve all bets after a dice roll by checking their status and updating player bankrolls accordingly.

### `player.py`
The `Player` class represents a participant in the game. Each player is initialized with a `bankroll` and a `strategy` function. The strategy function is called at different points in the game to determine which bets the player should make. The player's bankroll is updated by the `Table` as bets are won or lost.

### `bet.py`
This module provides the betting framework. It includes an abstract base class `Bet` that defines the interface for all bets (an amount, a `check` method, and a `payout` property). It also contains concrete implementations for various craps bets, such as `PassLineBet`, `DontPassBet`, `PlaceBet`, `OddsBet`, and `LayOddsBet`, each with its own rules for winning, losing, and payout calculation.

### `dice.py`
A simple utility class `Dice` that simulates rolling a pair of six-sided dice. It provides a `roll` method that returns the sum of the two dice and also keeps a running count of how many times each number (2 through 12) has been rolled.