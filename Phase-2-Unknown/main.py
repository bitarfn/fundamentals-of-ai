import numpy as np
import pygame
import matplotlib.pyplot as plt

from environment import THRESHOLDS
from environment import WallE_RL, PygameInit, ACTIONS
import os
#for show icons
os.chdir(os.path.dirname(os.path.abspath(__file__)))
pygame.init


def get_state(position, agent_power, trash_state):
    power_level = get_power_level(agent_power)
    return position, power_level, tuple(trash_state)


def get_power_level(agent_power):
    power_level = 0

    for index, value in enumerate(THRESHOLDS):
        if agent_power >= value:
            power_level = index + 1
    return power_level


def select_best_action(Q_table, state):
    if state in Q_table:
        qdict = Q_table[state]
        max_value = max(qdict.values())
        bests = [a for a, v in qdict.items() if abs(v - max_value) < 1e-9]
        return np.random.choice(bests)
    # match on same (power_level, remaining)
    candidates = []
    for s, qd in Q_table.items():
        if s[0] == state[0] and s[1] == state[1] :
            candidates.append(qd)

    if candidates:
        avg_q = {a: np.mean([c[a] for c in candidates]) for a in ACTIONS}
        max_value = max(avg_q.values())
        bests = [a for a, v in avg_q.items() if abs(v - max_value) < 1e-9]
        return np.random.choice(bests)

    # hamming match on bucket features
    best_s = None
    best_dist = None
    for s in Q_table.keys():
        if s[0] == state[0]:
            # compute sum absolute difference on numeric comps (indices 2,3,4)
            dist = abs(s[2] - state[2])
            if best_dist is None or dist < best_dist:
                best_dist = dist
                best_s = s

    if best_s is not None:
        qdict = Q_table[best_s]
        max_value = max(qdict.values())
        bests = [a for a, v in qdict.items() if abs(v - max_value) < 1e-9]
        return np.random.choice(bests)

    # last fallback
    return np.random.choice(ACTIONS)

def print_policy_map(Q_table, grid_size=8, reference_power=1, reference_trash=(True, True, True, True, True, True)):
    action_symbols = {0: '↑', 1: '↓', 2: '←', 3: '→'}
    policy_grid = [[' ' for _ in range(grid_size)] for _ in range(grid_size)]

    for r in range(grid_size):
        for c in range(grid_size):
            state = (r, c, reference_power, reference_trash)
            action = select_best_action(Q_table, state)
            policy_grid[r][c] = action_symbols.get(action, '?')

    print("Policy Map (Best Action per Position):")
    for row in policy_grid:
        print(' '.join(row))


if __name__ == "__main__":
    pygame.init()
    FPS = 2
    env = WallE_RL()
    screen, clock = PygameInit.initialization()

    # --- Project Parameters ---
    # These parameters are part of the problem definition
    MAX_ACTIONS_PER_EPISODE = 200
    NUM_TEST_EPISODES = 5

    NUM_TRAIN_EPISODES = 70000
    ALPHA = 0.1
    GAMMA = 0.99
    EPSILON = 1.0
    MIN_EPSILON = 0.01
    EPSILON_DECAY = 0.999
    VALUE_DIFF_THRESHOLD = 0.01

    Q_table = {}
    reward_history = []
    moving_avg_history = []
    q_change_history = []
    last_Q_snapshot = None

    print(f"Starting train run for {NUM_TRAIN_EPISODES} episodes...")

    for episode in range(NUM_TRAIN_EPISODES):
        agent_position, agent_power = env.reset()
        trash_state = [True for _ in range(6)]
        done = False
        total_reward = 0

        while not done:
            state = get_state(agent_position, agent_power, trash_state)

            if state not in Q_table:
                Q_table[state] = {a: 0.0 for a in ACTIONS}

            if np.random.rand() < EPSILON:
                action = np.random.choice(ACTIONS)
            else:
                action = select_best_action(Q_table, state)

            next_state_position, reward, next_trash_state, done, next_agent_power = env.step(action)

            next_state = get_state(next_state_position, next_agent_power, next_trash_state)

            if next_state not in Q_table:
                Q_table[next_state] = {a: 0.0 for a in ACTIONS}

            max_Q_value_of_next_state = max(Q_table[next_state].values())
            target = reward + (GAMMA * max_Q_value_of_next_state)
            Q_table[state][action] += ALPHA * (target - Q_table[state][action])

            agent_position = next_state_position
            agent_power = next_agent_power
            trash_state = next_trash_state
            total_reward += reward
        EPSILON = max(MIN_EPSILON, EPSILON * EPSILON_DECAY)
        reward_history.append(total_reward)

        if len(reward_history) >= 100:
            moving_avg = np.mean(reward_history[-100:])
        else:
            moving_avg = np.mean(reward_history)
        moving_avg_history.append(moving_avg)

        diff = 0
        if last_Q_snapshot is not None:
            for s in Q_table:
                if s in last_Q_snapshot:
                    for a in ACTIONS:
                        diff += abs(Q_table[s][a] - last_Q_snapshot[s][a])
            q_change_history.append(diff)
        else:
            diff = float('inf')
            q_change_history.append(diff)
            

        if episode % 1000 == 0:
            last_Q_snapshot = {s: Q_table[s].copy() for s in Q_table}

        if episode % 1000 == 0:
            print(
                f"Episode {episode} reward: {total_reward:.0f}, epsilon: {EPSILON:.4f},MA100={moving_avg:.1f},Q_change={diff:.4f}")
        if diff < VALUE_DIFF_THRESHOLD :
            print(f"Convergence reached at episode {episode} with Value Difference {diff:.4f} < {VALUE_DIFF_THRESHOLD}")
            break
    print(f"Finished train run for {NUM_TRAIN_EPISODES} episodes...")

    try:
        plt.figure(figsize=(10, 4))
        plt.plot(moving_avg_history)
        plt.title("Moving Average Reward (window=100)")
        plt.xlabel("Episode")
        plt.ylabel("Reward")
        plt.show()

        plt.figure(figsize=(10, 4))
        plt.plot(q_change_history)
        plt.title("Q-table Change Per Episode")
        plt.xlabel("Episode")
        plt.ylabel("L1 Change")
        plt.show()
    except:
        pass
    print_policy_map(Q_table)

    episode_rewards = []

    print(f"Starting test run for {NUM_TEST_EPISODES} episodes...")

    # Main game loop (for 5 test episodes)
    for episode in range(NUM_TEST_EPISODES):

        # ------------------------------------------------------------------
        # This section resets the environment for the start of each new episode
        agent_position, agent_power = env.reset()
        # ------------------------------------------------------------------

        trash_state = trash_state = [True for _ in range(6)]
        running = True
        total_reward = 0

        while running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

            # Render the environment
            env.render(screen)

            # -------------------------------- #
            #     Implement your logic here    #
            # -------------------------------- #
            current_state = get_state(agent_position, agent_power, trash_state)
            # Currently, this is a "Random Policy".
            # You must replace this section with your Q-Learning logic.
            # Your agent needs to select an 'action' based on the current 'state'.
            action = select_best_action(Q_table, current_state)
            # if current_state not in Q_table:
            #     action = np.random.choice(ACTIONS)
            # else:
            #     action = max(Q_table[current_state], key=Q_table[current_state].get)

            # -------------------------------- #
            #     Execute the action           #
            # -------------------------------- #
            #
            # The env.step() function returns the information needed for learning.
            # In this random template, we only need 3 of the 5 returned values.
            #
            next_state_position, reward, next_trash_state, done, next_agent_power = env.step(action)

            # Update the current state and total reward
            agent_position = next_state_position
            total_reward += reward
            trash_state = next_trash_state
            agent_power = next_agent_power

            # Check if the episode is over
            if done:
                print(f"Episode {episode + 1} finished with reward: {total_reward:.0f}")
                episode_rewards.append(total_reward)
                running = False
                break

            pygame.display.flip()
            clock.tick(FPS)

    print("-" * 30)
    print(f"MEAN REWARD (Random Policy): {np.mean(episode_rewards)}")
    pygame.quit()