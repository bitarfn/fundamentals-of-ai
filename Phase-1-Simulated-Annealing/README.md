# Phase 1 - Simulated Annealing for DNA Center

Implementation of local search algorithms for finding the center of a set of DNA sequences as part of the **Fundamentals and Applications of Artificial Intelligence** course.

## Overview

This project addresses the problem of finding the center of a set of DNA sequences using local search and optimization algorithms.

Each DNA sequence consists of the four nucleotide bases:

- A
- C
- G
- T

The goal is to find a DNA sequence that minimizes the maximum Hamming distance from all DNA sequences in the input set.

The project focuses on implementing and evaluating:

- Hill Climbing
- Simulated Annealing

A Brute Force algorithm is also provided for validation and comparison.

## Problem Definition

For two DNA sequences of equal length, their distance is defined as the Hamming distance:

```text
dist(a, b) = number of positions where a[i] != b[i]
The center of a set of DNA sequences is a sequence that minimizes the maximum distance from all sequences in the set.

The evaluation function is therefore defined as:

f(a) = max dist(a, i)
       i in S
where S is the set of input DNA sequences.

The minimum possible value of this function is called the radius of the set.

## Objective

The main objective of this project is to find a DNA center and its corresponding radius using local search algorithms.

The project particularly focuses on Simulated Annealing, which can accept worse solutions with a certain probability in order to reduce the possibility of getting trapped in local optima.

## State Representation

A state is represented as a DNA sequence with the same length as the input DNA sequences.

The initial state is generated randomly using the DNA alphabet:

A, C, G, T
## Implemented Functions

The notebook contains implementations for the following components:

Initialize State

initialize_state

Generates a random DNA sequence of the required length as the initial state of the search.

Evaluation Function

calculate_evaluation

Calculates the radius of a candidate DNA sequence by finding its maximum Hamming distance from all input DNA sequences.

Neighbor Generation

get_neighbor_state

Generates a random neighboring state by changing exactly one character of the current DNA sequence.

Generate All Neighbors

get_all_neighbors

Generates all possible neighboring states of a given DNA sequence.

A neighbor differs from the original state in exactly one position.

Hill Climbing

The Hill Climbing algorithm is implemented as a descent-based local search method.

At each iteration, all neighboring states are evaluated and the algorithm moves to the best neighbor if it provides an improvement.

The algorithm stops when no neighboring state has a lower evaluation value or the maximum number of iterations is reached.

Simulated Annealing

Simulated Annealing is the main optimization algorithm studied in this part of the project.

Unlike Hill Climbing, Simulated Annealing can accept a worse neighboring state with a certain probability.

For a worse neighboring state, the acceptance probability is based on:

P = exp(-Δf / T)

where:

Δf is the increase in the evaluation value.
T is the current temperature.

At high temperatures, worse states are more likely to be accepted. As the temperature decreases, the algorithm becomes more selective.

This behavior allows Simulated Annealing to escape local optima and explore the search space more effectively.

## Parameters

The Simulated Annealing implementation uses the following parameters:

alpha - temperature decay rate
initial_temp - initial temperature
max_iteration - maximum number of iterations
min_temperature - minimum temperature and termination condition

Different values of alpha are tested to analyze the effect of the cooling rate on the algorithm.

## Validation

The implementations are evaluated by comparing the results of:

Simulated Annealing
Hill Climbing
Brute Force

The algorithms are compared based on:

Final solution
Final radius
Execution time

The Brute Force algorithm is used as a reference for validating the solutions produced by the local search algorithms.

## Convergence Analysis

The convergence behavior of Hill Climbing and Simulated Annealing is visualized by plotting the evaluation value over the iterations.

These plots provide a way to compare how the two algorithms improve their solutions during the search process.

## Effect of Alpha

The effect of the temperature decay parameter alpha is also analyzed.

Different values of alpha are tested, including:

0.8
0.9
0.95

The resulting convergence behavior and final solutions can then be compared to study the effect of the cooling rate on Simulated Annealing.

## Libraries

The project uses the following Python libraries:

NumPy
Matplotlib
Random
Time

## Installation

Install the required Python packages using:

pip install numpy matplotlib

## How to Run

Open main.ipynb using Jupyter Notebook, JupyterLab, or VS Code.

Run the notebook cells in order.

The notebook performs the following steps:

Define the DNA center problem
Generate an initial state
Calculate the evaluation function
Generate neighboring states
Run Hill Climbing
Run Simulated Annealing
Compare the algorithms with Brute Force
Analyze convergence
Analyze the effect of the alpha parameter
## Project Structure
Phase-1-Simulated-Annealing/
│
├── main.ipynb
└── README.md
## My Contribution

The following components were implemented as part of my coursework:

Random state initialization
Evaluation function based on Hamming distance
Neighbor generation
Generation of all neighboring states
Hill Climbing algorithm
Simulated Annealing algorithm
Algorithm comparison
Convergence analysis
Analysis of the effect of the cooling rate parameter

The project was developed based on the requirements and implementation guidelines provided as part of the course.

## Course

Fundamentals and Applications of Artificial Intelligence

Phase 1 - Simulated Annealing for DNA Center