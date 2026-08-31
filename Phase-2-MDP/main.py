import numpy as np
import pygame
import random
import copy
from environment import WallE, PygameInit , GOOD_TRASH_REWARD,GOAL_REWARD,ENEMY_REWARD ,DEFAULT_REWARD 
import os
import pygame
from collections import deque
import matplotlib.pyplot as plt
#for show icons
os.chdir(os.path.dirname(os.path.abspath(__file__)))
pygame.init

# -------------------------------- #
#     Implement your code here     #
# -------------------------------- #
class MySolver(WallE):
    def actions_model(self, reward_map, return_convergence=False):
        """
        Implement your MDP solver (e.g., Value Iteration) here.
        This function receives a reward_map and must return an 8x8 policy table.

        HINT: Access private members from the WallE base class using their "mangled" names:
              - self._WallE__grid_size
              - self._WallE__probability_dict
              - self._WallE__calculate_transition_model(...)
        """
    
        grid_size = self._WallE__grid_size
        probability_dict = self._WallE__probability_dict
        transition_table = self._WallE__calculate_transition_model(grid_size,probability_dict,reward_map)
        for state in list(transition_table.keys()):
            r, c = state
            if self.grid[r][c][0] == 'B':
                del transition_table[state]
                continue
        gamma = 0.99
        theta = 0.00000001
        max_iter = 10000
        V = np.zeros((grid_size,grid_size))
        convergence_history = []
        
        for t in range(max_iter):
            delta = 0
            for r in range(grid_size):
                for c in range(grid_size):
                    if self.grid[r][c][0] == 'B':
                       continue
                    v_old = V[r,c]
                    max_q = float('-inf')
                    for a in range(4):
                        q = 0
                        for prob, next_state, reward in transition_table[(r,c)][a]:
                            nr , nc = next_state
                            q += prob *(reward + gamma* V[nr,nc])
                        if q > max_q:
                            max_q = q
                    V[r,c] = max_q
                    delta = max(delta,abs(v_old - V[r,c]))
            convergence_history.append(delta)
            if delta < theta:
                break
        #extract policy
        policy = np.full((grid_size,grid_size),-1,dtype=np.int8)
        for r in range(grid_size):
            for c in range(grid_size):
                if self.grid[r][c][0] == 'B':
                    continue
                state = (r,c)
                best_a = 0
                best_q = float('-inf')
                for a in range(4):
                    q = 0
                    for prob,next_state,rew in transition_table[state][a]:
                        nr , nc = next_state
                        q += prob *(rew + gamma* V[nr,nc])
                    if q>best_q:
                        best_q = q
                        best_a = a
                policy[r,c] = best_a
        if return_convergence:
            return policy,V,convergence_history
        return policy

# -------------------------------- #
#     Implement your code here     #
# -------------------------------- #
# This function is needed to build the 'goal_table'
def build_reward_map(env):
    """
       Build and return the goal-oriented reward_map (used to create goal_table).
       A very simple and basic implementation
    """
    grid_size = env._WallE__grid_size
    reward_map = [[DEFAULT_REWARD for _ in range(grid_size)] for _ in range(grid_size)]
    for r in range(grid_size):
        for c in range(grid_size):
            tile  = env.grid[r][c][0]
            if tile == 'F':
                reward_map[r][c] = GOAL_REWARD
            elif tile == 'E':
                reward_map[r][c] = ENEMY_REWARD
            elif tile == 'S':
                reward_map[r][c] = -200
    return reward_map

def make_target_reward_map(env,target):
    grid_size = env._WallE__grid_size
    reward_map = [[DEFAULT_REWARD for _ in range(grid_size)] for _ in range(grid_size)]
    target_val = env.grid[target[0]][target[1]][1]
    reward_map[target[0]][target[1]] = GOOD_TRASH_REWARD
    for r in range(grid_size):
        for c in range(grid_size):
            tile , val =env.grid[r][c]
            if tile == 'E':
                reward_map[r][c] = ENEMY_REWARD
            elif tile == 'F':
                reward_map[r][c] = -500
            elif tile == 'S' and (r,c)!=target:
                if val > target_val:
                    reward_map[r][c] = -1000
                else:
                    reward_map[r][c] = -100
    return reward_map
                    

def build_all_tables(env,trash_pos):
    v_tables = {}
    for target in trash_pos:
        rmap = make_target_reward_map(env,target)
        policy = env.actions_model(rmap)
        v_tables[target] = policy
    return v_tables

def show_heat_map(env,goal_table):
    plt.figure(figsize=(10, 8))
    im = plt.imshow(goal_table, cmap='RdYlGn', origin='upper')  
    for i in range(8):
        for j in range(8):
            text = plt.text(j, i, f"{goal_table[i,j]:.1f}", ha="center", va="center", color="black", fontsize=9)

    plt.colorbar(im, label='Value Function (Higher = Better)')
    plt.title('Goal Policy Value Function Heatmap\n(Red = Bad, Green = Good)', fontsize=14, pad=20)
    plt.xlabel('Column')
    plt.ylabel('Row')
    plt.xticks(range(8))
    plt.yticks(range(8))
    plt.grid(True, alpha=0.3)
    plt.show()

def is_reachable(env,start,goal):
    grid_size = env._WallE__grid_size
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] 
    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            return True
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < grid_size and 0 <= nc < grid_size and (nr, nc) not in visited:
                tile = env.grid[nr][nc][0]
                if tile != 'B' and tile != 'E':
                    visited.add((nr, nc))
                    queue.append((nr, nc))
    return False
    
# -------------------------------- #
#     Implement your code here     #
# -------------------------------- #
#
#  Based on the project document, you must now:
#  1. Implement your reward functions.
#  2. Implement your main policy generation logic (pre-computation).
#  3. Implement your policy selection logic.
#  4. Implement the main game loop to run 5 episodes and average the score.



if __name__ == "__main__":

    FPS = 3
    env = MySolver()
    state = env.reset()

    # --- parameters for precomputed table scheme ---
    # don't change these in your final code
    THRESHOLDS = [5, 10, 20, 30, 40]
    MAX_MOVES_PER_EPISODE = 150
    REMAINING_CONST = 20

    # collect trash positions (fixed ordering) and values from the base grid
    trash_positions = env.get_trash_points()
    reachable_trash = []
    for pos in trash_positions:
        if is_reachable(env,(0,0),pos):
            reachable_trash.append(pos)

    # -------------------------------- #
    #     Implement your code here     #
    # -------------------------------- #
    # Build all V-Tables
    # (You need to implement all vtables and call it here)
    # v_tables_map = ...
    trash_list = [(pos, env.grid[pos[0]][pos[1]][1]) for pos in reachable_trash]
    trash_sorted = sorted(trash_list,key=lambda x:x[1])
    trash_pos_sorted = [p for p,v in trash_sorted]
    v_tables = build_all_tables(env,trash_pos_sorted)

    print("Building goal_table...")
    goal_reward_map = build_reward_map(env)
    goal_table, goal_V, convergence = env.actions_model(goal_reward_map, return_convergence=True)
    plt.figure(figsize=(10, 5))
    plt.plot(convergence)
    plt.title('Value Iteration Convergence for Goal Policy')
    plt.xlabel('Iteration')
    plt.ylabel('Max |V_new - V_old|')
    plt.yscale('log')
    plt.grid(True, alpha=0.3)
    plt.show()
    show_heat_map(env,goal_V)
    print("Finished building goal_table.")

    # ---------------------------#

    screen, clock = PygameInit.initialization()
    sum_of_all = 0

    # game loop
    for episode in range(5):
        running = True
        current = 0
        moves = 0
        state = env.reset()
        remaining_reachable_trash = reachable_trash.copy()
        while running:
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            env.render(screen)
            
            remaining_moves = MAX_MOVES_PER_EPISODE - moves
            current_pos = state
            if len(remaining_reachable_trash) == 0 or remaining_moves <=20:
                action_table = goal_table
            else:
                remaining_with_val = [(pos, env.grid[pos[0]][pos[1]][1]) for pos in remaining_reachable_trash]
                collectable = [(pos, val) for pos, val in remaining_with_val if val <= env.agent_value]
                if collectable:
                    def dist(p): return abs(p[0] - current_pos[0]) + abs(p[1] - current_pos[1])
                    target = min(collectable, key=lambda x: (dist(x[0]), x[1]))[0]
                elif remaining_with_val:
                    target = min(remaining_with_val, key=lambda x: dist(x[0]))[0]
                action_table = v_tables[target]
                    

            moves += 1

            # Get action from the selected policy
            action = action_table[state]
            
            agent_value_history = env.agent_value
            next_state, probability, reward_episode, done = env.step(action, THRESHOLDS)
            state = next_state
            current += reward_episode
            current_cell = env.grid[state[0]][state[1]]
            if current_cell[0] == 'T' and current_cell[1] == 0 and state in remaining_reachable_trash:
                remaining_reachable_trash.remove(state)
            
            if done or moves > MAX_MOVES_PER_EPISODE:
                moves = 0
                print(f"episode {episode} current_score: {current}")
                print(f"agent_value at end: {env.agent_value}")
                sum_of_all += current
                break

            pygame.display.flip()
            clock.tick(FPS)

    print(f"Average score: {sum_of_all / 5}")
    pygame.quit()
