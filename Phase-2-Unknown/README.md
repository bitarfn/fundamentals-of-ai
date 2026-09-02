# Phase 2 - Unknown Environment

This project is the Unknown Environment part of Phase 2 of the Fundamentals of Artificial Intelligence course.

## Overview

In this project, WALL-E operates in an unknown stochastic environment and must learn how to navigate through the grid and collect rewards without having access to the environment's transition model in advance.

Unlike the MDP part of Phase 2, where the transition model is explicitly available and Value Iteration is used to compute an optimal policy, in this project the agent learns the best actions through interaction with the environment.

The main approach used in this project is **Q-Learning**, a model-free Reinforcement Learning algorithm.

## Environment

The environment is represented as a grid in which WALL-E can move using four possible actions:

```text
0 -> Up
1 -> Down
2 -> Left
3 -> Right
```

The environment contains different types of cells, including:

* Trash with different reward values
* Enemies
* Buildings that act as obstacles
* A plant representing the final goal
* WALL-E as the agent

The environment is stochastic, meaning that the result of an action is not always deterministic.

## Q-Learning

The project uses Q-Learning to learn the value of taking an action in a particular state.

The Q-table stores an estimated value for each state-action pair:

```text
Q(s, a)
```

During training, the agent repeatedly interacts with the environment and updates the Q-values based on the observed rewards and the estimated value of the next state.

The Q-Learning update rule is:

```text
Q(s,a) ← Q(s,a) + α [r + γ max Q(s',a') - Q(s,a)]
```

where:

* `s` is the current state
* `a` is the selected action
* `r` is the received reward
* `s'` is the next state
* `α` is the learning rate
* `γ` is the discount factor

Through repeated interactions, the Q-table gradually learns which actions are more beneficial in different states.

## Exploration and Exploitation

During training, the agent needs to balance between:

* **Exploration**: trying different actions to discover better strategies
* **Exploitation**: selecting the action with the highest learned Q-value

An epsilon-greedy strategy is used for this purpose.

With probability `ε`, the agent chooses a random action. Otherwise, it selects the action with the highest Q-value for the current state.

The exploration rate is gradually reduced during training so that the agent initially explores the environment and later relies more on its learned policy.

## Training

The agent is trained by running multiple episodes in the environment.

For each episode:

1. WALL-E is placed in an initial state.
2. An action is selected using the epsilon-greedy strategy.
3. The action is executed in the environment.
4. The resulting state and reward are observed.
5. The corresponding Q-value is updated.
6. The process continues until the episode terminates.

After training, the learned Q-table is used to select actions without further random exploration.

## Execution

The learned policy is evaluated by running WALL-E in the environment and observing its behavior.

The program uses PyGame to visualize the environment and the movement of WALL-E.

The final performance can be evaluated using the obtained reward and the agent's ability to reach the goal while collecting valuable trash and avoiding harmful cells.

## Visualization

PyGame is used to display the environment visually.

The visualization includes:

* WALL-E
* Trash cells
* Enemy cells
* Buildings
* The plant
* Other environment elements

This makes it possible to observe the behavior of the learned agent directly.

## Project Structure

```text
Phase 2 - Unknown/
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
        ├── Hunter.png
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

Install the required packages using:

```bash
pip install numpy pygame
```

## How to Run

Open a terminal in the project directory and run:

```bash
python main.py
```

The program trains the Q-Learning agent and then evaluates the learned policy in the environment.

## Course

**Fundamentals of Artificial Intelligence - Phase 2**

Topic: **Reinforcement Learning and Q-Learning**
