# Phase 2 - Markov Decision Process (MDP)

This project is the MDP part of Phase 2 of the Fundamentals of Artificial Intelligence course.

## Overview

In this project, WALL-E operates in an 8×8 stochastic grid environment. The agent starts at `(0, 0)` and must collect trash, avoid enemies and buildings, manage its limited power, and finally reach the plant at `(7, 7)`.

Because the environment is stochastic, an intended action is not always executed. For each state and action, the intended movement has a randomly generated probability between 0.60 and 0.80, while the remaining probability is equally divided between the two neighboring actions.

The main objective is to use a Markov Decision Process (MDP), specifically **Value Iteration**, to generate policies that maximize the expected cumulative reward.

## Environment

The environment contains:

* An 8×8 grid
* 8 trash cells with values from `{5, 10, 20, 30, 40}`
* 2 enemy cells
* 8 building cells that act as obstacles
* A goal cell containing the plant
* Four actions: Up, Down, Left, Right
* Stochastic action outcomes
* A limited number of movements per episode

WALL-E starts with power `5`. Its effective power level changes as it successfully collects trash.

## Rewards

The environment uses the following rewards:

| Event                                    |                                 Reward |
| ---------------------------------------- | -------------------------------------: |
| Normal movement                          |                                     -1 |
| Successfully collecting trash            |              +250 plus the trash value |
| Collecting trash with insufficient power | Relative reward based on current power |
| Reaching the plant                       |                                   +400 |
| Encountering an enemy                    |                                   -400 |

The reward maps used by the solver are customized for different objectives. In particular, the implementation uses separate reward maps for reaching the final goal and for targeting individual trash cells.

## MDP and Value Iteration

The `MySolver` class extends the provided `WallE` environment and implements the MDP solver in `actions_model`.

The implementation follows the Value Iteration procedure:

1. Build the transition model from the environment's stochastic action probabilities.
2. Initialize the value function `V` to zero.
3. Repeatedly update each state's value using the Bellman optimality equation.
4. Stop when the maximum value change becomes smaller than the convergence threshold.
5. Extract the action with the highest expected value for every non-building state.

The implementation uses:

* Discount factor: `γ = 0.99`
* Convergence threshold: `θ = 1e-8`
* Maximum iterations: `10000`

The resulting policy is represented as an 8×8 NumPy array, where actions are encoded as:

```text
0 -> Up
1 -> Down
2 -> Left
3 -> Right
```

Building cells contain `-1` because WALL-E cannot occupy them.

## Policy Precomputation

A single policy is not sufficient for the complete task because the value of collecting a particular trash item depends on WALL-E's current power level and the values of the remaining trash.

The implementation therefore precomputes policies for individual trash targets. For every reachable trash cell, a target-specific reward map is constructed and Value Iteration is applied to obtain its policy.

A separate goal-oriented policy (`goal_table`) is also computed to guide WALL-E toward the plant.

During each episode, the policy selector chooses between these precomputed policies according to the current situation. When there are no remaining reachable trash items, or when the remaining movement budget becomes small, the goal policy is selected.

## Visualization

The implementation provides two visualizations using Matplotlib:

* **Value Iteration convergence plot**: shows the maximum change in the value function across iterations.
* **Value function heatmap**: visualizes the value of different grid states for the goal-oriented policy.

The game environment itself is rendered using PyGame.

## Project Structure

```text
MDP/
├── main.py
├── environment.py
├── README.md
└── Env/
    └── icons/
        ├── 5.png
        ├── 10.png
        ├── 20.png
        ├── 30.png
        ├── 40.png
        ├── BIMAX.png
        ├── building.png
        ├── enemy.png
        ├── flower.png
        ├── ice.png
        ├── snow.png
        ├── trash.png
        └── wall-e.png
```

## Requirements

* Python 3
* NumPy
* PyGame
* Matplotlib

Install the required packages with:

```bash
pip install numpy pygame matplotlib
```

## How to Run

Run the program from the `MDP` directory:

```bash
python main.py
```

The program first precomputes the required policies using Value Iteration. It then runs five episodes in the PyGame environment and reports the score of each episode and the average score.

## Course

**Fundamentals of Artificial Intelligence - Phase 2**

Topic: **Markov Decision Process (MDP) and Value Iteration**
