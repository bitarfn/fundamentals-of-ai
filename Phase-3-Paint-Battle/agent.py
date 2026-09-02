from src.env import *
from src.agent import Agent
import numpy as np
from collections import deque

TEAM1 = 1
TEAM2 = 2


class MinimaxAgent(Agent):
    def __init__(self,
                 name="Minimax_aiFriend",
                 avatar_path="src/icons/Ankin.png",
                 color=(180, 0, 255)
                 ):
        super().__init__(name, avatar_path, color)
        self.max_depth = 6
        self.visited_table = {}
        self.distance_cache = {}
        self.threshold = 0
    
    def bfs_distance(self,grid):
        R, C = grid.shape
        walkable = [(r, c) for r in range(R) for c in range(C) if grid[r, c] != 'R']
        
        self.distance_cache.clear()
        
        for start in walkable:
            visited = np.zeros((R, C), dtype=bool)
            q = deque([start])
            visited[start[0], start[1]] = True
            dist_map = {start: 0}
            
            while q:
                r, c = q.popleft()
                current_dist = dist_map[(r, c)]
                
                for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < R and 0 <= nc < C 
                        and not visited[nr, nc] 
                        and grid[nr, nc] != 'R'):
                        visited[nr, nc] = True
                        q.append((nr, nc))
                        dist_map[(nr, nc)] = current_dist + 1
            for goal in walkable:
                self.distance_cache[(start, goal)] = dist_map.get(goal, 1000)
    def get_distance(self,start,goal):
        if start is None or goal is None:
            return 1000
        key = (start, goal)
        if key in self.distance_cache:
            return self.distance_cache[key]
        rev_key = (goal, start)
        if rev_key in self.distance_cache:
            return self.distance_cache[rev_key]
        return 1000
        

    def evaluate_state(self, state: PBState):
        if state.is_terminal():
            if not state.alive1 and not state.alive2:
                return 0
            if self.team == TEAM1:
                return 100000 if state.alive1 else -100000
            else:
                return 100000 if state.alive2 else -100000
            
        if self.team == TEAM1:
            my_team = TEAM1
            opp_team = TEAM2
            my_pos = state.p1
            opp_pos = state.p2
            my_alive = state.alive1
            opp_alive = state.alive2
        else:
            my_team = TEAM2
            opp_team = TEAM1
            my_pos = state.p2
            opp_pos = state.p1
            my_alive = state.alive2
            opp_alive = state.alive1

        if not my_alive:
            return -100000
        if not opp_alive:
            return 100000
        my_score = np.sum(state.paint == my_team)
        opp_score = np.sum(state.paint == opp_team)
        score_diff = my_score - opp_score
        
        #be far at first, come closer at the end
        step_ratio = state.step / MAX_STEPS
        distance_score = 0
        if my_pos and opp_pos :
            dist = abs(my_pos[0] - opp_pos[0]) + abs(my_pos[1] - opp_pos[1])
            distance_score = (1-step_ratio) * dist - step_ratio * dist

        
        my_mob = len(state.get_successors(my_team))
        opp_mob = len(state.get_successors(opp_team))
        mobility_diff = my_mob - opp_mob

        #control center
        R,C = state.grid.shape
        center_score = 0
        if my_pos:
            cx,cy = R // 2 ,C // 2
            my_center_dist = abs(my_pos[0] - cx) + abs(my_pos[1] - cy)
            center_score = -my_center_dist * 0.5
        
        score = 0
        score += score_diff * 12
        score += distance_score 
        score += mobility_diff * 5
        score += center_score

        return score
    
    def minimax(self, state: PBState, depth: int, alpha: float, beta: float, maximizing: bool):
        state_key = (
            state.p1, state.p2,
            state.alive1, state.alive2,
            hash(state.paint.tobytes())
        )
        visited_table_key = (state_key, depth, maximizing)
        if visited_table_key in self.visited_table:
            return self.visited_table[visited_table_key]

        if depth == 0 or state.is_terminal():
            value = self.evaluate_state(state)
            self.visited_table[visited_table_key] = (None, value)
            return None, value

        team = self.team if maximizing else (3 - self.team)
        successors = state.get_successors(team)

        scored = []
        for action, paint, p1, p2, step, a1, a2 in successors:
            new_state = PBState(state.grid, paint, p1, p2, step, a1, a2)
            scored.append((self.evaluate_state(new_state), action, paint, p1, p2, step, a1, a2))

        if maximizing:
            scored.sort(reverse=True)
        else:
            scored.sort()

        best_action = None
        if maximizing:
            best_val = -float('inf')
            for _, action, paint, p1, p2, step, a1, a2 in scored:
                new_state = PBState(state.grid, paint, p1, p2, step, a1, a2)
                _, val = self.minimax(new_state, depth - 1, alpha, beta, False)
                if val > best_val:
                    best_val = val
                    best_action = action
                alpha = max(alpha, best_val)
                if beta <= alpha:
                    break
        else:
            best_val = float('inf')
            for _, action, paint, p1, p2, step, a1, a2 in scored:
                new_state = PBState(state.grid, paint, p1, p2, step, a1, a2)
                _, val = self.minimax(new_state, depth - 1, alpha, beta, True)
                if val < best_val:
                    best_val = val
                    best_action = action
                beta = min(beta, best_val)
                if beta <= alpha:
                    break

        self.visited_table[visited_table_key] = (best_action, best_val)
        return best_action, best_val



    def get_action(self, state: PBState):
        action, _ = self.minimax(state, self.max_depth, -float('inf'), float('inf'), True)
        
        if action is None:
            valid_actions = [a for a, *_ in state.get_successors(self.team)]
            if valid_actions:
                action = random.choice(valid_actions)

        return action
