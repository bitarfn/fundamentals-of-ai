# Phase 1 - Search Algorithms

This project was developed as part of the **Fundamentals and Applications of Artificial Intelligence** course.

The goal of this phase is to implement different uninformed and informed search algorithms to help an agent navigate through a grid-based environment, collect all target stars, avoid obstacles and enemies, and complete the given task.

## Implemented Algorithms

The following search algorithms are implemented in this project:

- Breadth-First Search (BFS)
- Uniform-Cost Search (UCS)
- Depth-Limited Search (DLS)
- Iterative Deepening Search (IDS)
- A* Search

## Environment

The project uses a grid-based game environment in which an agent must navigate through the map and collect target stars while avoiding obstacles and a moving enemy.

The environment contains different elements, including:

- Agent
- Target stars
- Moving enemy
- Bushes
- Rocks
- Grass

Different terrain types may have different movement costs, while some cells cannot be traversed.

Three different maps are provided for testing the implemented algorithms:

- Easy
- Medium
- Hard

The environment also provides information about the execution of the search algorithms, including the final score, number of expanded nodes, search time, number of actions, and number of steps.

## Search Algorithms

### Breadth-First Search (BFS)

Breadth-First Search explores the search space level by level. It is suitable for finding a shortest path when the cost of each action is uniform.

### Uniform-Cost Search (UCS)

Uniform-Cost Search expands the state with the lowest accumulated path cost. Unlike BFS, UCS takes different movement costs into account.

### Depth-Limited Search (DLS)

Depth-Limited Search is a depth-first search algorithm with a predefined maximum depth. The depth limit prevents the algorithm from exploring paths beyond the specified depth.

### Iterative Deepening Search (IDS)

Iterative Deepening Search repeatedly performs depth-limited searches while gradually increasing the depth limit. This approach combines characteristics of depth-first and breadth-first search.

### A* Search

A* Search combines the cost of reaching the current state with a heuristic estimate of the remaining cost.

The evaluation function is:

f(n) = g(n) + h(n)

where:

- g(n) is the cost of reaching the current state.
- h(n) is the heuristic estimate of the remaining cost.

A* is used as the informed search algorithm in this project.

## My Contribution

The search algorithms and the related problem-solving logic in `main.py` were implemented as part of my coursework.

The game environment, maps, and supporting assets were provided by the course teaching staff and are included as dependencies required to run and test the implemented algorithms.

## Project Structure

Phase-1-Search-Algorithms/

├── main.py

├── requirements.txt

├── README.md

└── env/

    ├── env.py

    └── src/

        ├── maps/

        │   ├── easy.txt

        │   ├── medium.txt

        │   └── hard.txt

        └── icons/

            ├── agent.png

            ├── bird.png

            ├── bird2.png

            ├── bush.png

            ├── egg.png

            ├── enemy.png

            ├── fog.png

            ├── grass.png

            ├── pig.png

            ├── rock.png

            └── star.png

## Requirements

This project requires Python and the following packages:

- NumPy
- Pygame

The required packages are listed in `requirements.txt`.

To install the required dependencies, run:

pip install -r requirements.txt

## How to Run

Clone the repository and navigate to the project directory.

Then run:

python main.py

The search algorithm and the environment configuration can be selected or modified in `main.py`.

## Evaluation

The implemented algorithms can be tested on the provided Easy, Medium, and Hard environments.

The execution results include information such as search time, number of expanded nodes, number of actions, number of steps, and final score.

The A* algorithm is evaluated based on the number of expanded nodes in the provided environments.

## Course

**Fundamentals and Applications of Artificial Intelligence**

**Phase 1 - Search Algorithms**
