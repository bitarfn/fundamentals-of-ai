# Phase 3 - Paint Battle

This project is the Phase 3 assignment for the Fundamentals of Artificial Intelligence course.

## Overview

**Paint Battle** is a competitive two-player grid game in which two agents move through a map and compete to control territory. The objective is to build an intelligent agent using **adversarial search** techniques.

The implemented AI uses **Minimax with Alpha-Beta pruning** together with a heuristic evaluation function to select actions in non-terminal game states.

## Game Environment

The game is played on a grid containing walkable cells and obstacles. Two players take alternating turns and paint the cells they visit.

The environment also supports territory capture and player elimination. A game ends when a player is eliminated, the maximum number of steps is reached, or all walkable cells have been painted.

The environment provides several maps that can be selected when creating the `PaintBattle` object.

## AI Agent

The main implementation is provided in `example_agent.py` through the `MinimaxAgent` class.

The agent performs the following steps when selecting an action:

1. Generate the possible successor states for the current player.
2. Evaluate successor states using a heuristic evaluation function.
3. Search the game tree using Minimax.
4. Use Alpha-Beta pruning to eliminate branches that cannot affect the final decision.
5. Return the action associated with the best evaluated state.

The search depth is limited to avoid exploring the complete game tree.

## Heuristic Evaluation

Because searching until a terminal state is usually impractical, the agent evaluates non-terminal states using several features.

The implemented evaluation function considers:

- Difference between the territory controlled by the two teams
- Distance between the two players
- Mobility of each player, based on the number of available successor actions
- Distance of the agent from the center of the map
- Terminal states and player survival

The heuristic weights these features to estimate whether a state is favorable for the current agent.

The distance component also changes according to the progress of the game: the agent prefers different positioning behavior during earlier and later stages of the game.

## Minimax

Minimax models the game as a two-player adversarial search problem.

At maximizing levels, the agent selects the successor with the highest evaluation. At minimizing levels, it assumes that the opponent will select the successor that minimizes the agent's evaluation.

The search is depth-limited, with a maximum depth of 6 in the current implementation.

## Alpha-Beta Pruning

Alpha-Beta pruning is integrated into the Minimax implementation using two bounds:

- `alpha`: the best value that the maximizing player can guarantee so far
- `beta`: the best value that the minimizing player can guarantee so far

A branch is pruned when:

```text
beta <= alpha
```

This reduces the number of states that need to be explored without changing the result of Minimax.

## Search Optimization

The implementation also uses a visited-state table to cache previously evaluated states. A state is represented using the players' positions, their alive status, the current search depth, the maximizing/minimizing level, and the painted grid.

A BFS-based distance cache is also implemented to calculate distances between walkable cells. This functionality is prepared in the agent for distance-based reasoning.

## Project Structure

```text
Phase 3 - Paint Battle/
├── example_agent.py
├── example_main.py
├── README.md
└── src/
    ├── agent.py
    ├── env.py
    ├── manual_policy.py
    ├── bin/
    │   └── enemies.*
    ├── icons/
    │   ├── Ankin.png
    │   ├── DarthMaul.png
    │   ├── DustPig.png
    │   ├── Han.png
    │   └── MrSibil.png
    └── maps/
        ├── map1.txt
        ├── map2.txt
        ├── map3.txt
        └── map4.txt
```

## Requirements

- Python 3
- NumPy
- PyGame

Install the Python dependencies with:

```bash
pip install numpy pygame
```

The `src/bin` directory contains the provided compiled enemy modules required by the game environment. These binaries are platform- and Python-version-specific.

## How to Run

Run the program from the project root:

```bash
python example_main.py
```

The current configuration runs the game on `map2` with `MinimaxAgent` playing against the provided `MrSibil` agent.

The map and opponent can be changed in `example_main.py`.

## Course

**Fundamentals of Artificial Intelligence - Phase 3**

Topic: **Adversarial Search, Minimax, Alpha-Beta Pruning, and Heuristic Evaluation**
