from env.env import play
from queue import PriorityQueue
from queue import Queue

import sys

from pygame.examples.go_over_there import target_position

sys.setrecursionlimit(10000)

from env.env import GRASS_PASSING_COST
import heapq

def create_bfs_key(state):
    """

    Creates a unique key for BFS/UCS.
    The key includes:
      - The agent's position
      - The set of remaining targets
      - The current step count (to represent the enemy's movement cycle)
    """
    agent_pos = state.get_agent_position()
    targets = state.get_targets_frozenset()

    # Include the current step number (enemy movement cycle)
    # If 'step' doesn't exist, default to 0
    step = getattr(state, "step", 0)

    return (agent_pos, targets, step)


def ucs(initial_state):
    tie_breaker = 0

    frontier = PriorityQueue()
    # Each element in the frontier: (total_cost, tie_breaker, state, path)
    frontier.put((0, tie_breaker, initial_state, []))

    # explored keeps track of the lowest known cost for each state
    explored = {create_bfs_key(initial_state): 0}

    while not frontier.empty():
        cost_so_far, _, current_state, path_to_current = frontier.get()

        # Goal check
        if current_state.is_goal_state():
            return path_to_current

        # Get all possible successors (with the new argument toward_walls=True)
        for action, cost_of_action, next_state in current_state.get_successors(toward_walls=True):

            # Skip states where the agent collides with an enemy
            if next_state.is_collision_state():
                continue

            next_state_key = create_bfs_key(next_state)
            new_cost = cost_so_far + cost_of_action

            if next_state_key not in explored or new_cost < explored[next_state_key]:
                explored[next_state_key] = new_cost
                new_path = path_to_current + [action]
                tie_breaker += 1
                frontier.put((new_cost, tie_breaker, next_state, new_path))

    # If no solution is found
    """
    Creates a unique, hashable key for BFS.
    Includes agent position, the frozenset of remaining targets, and the step count (cycle of the enemy).
    """
    agent_pos = state.get_agent_position()#position of agent
    targets = state.get_targets_frozenset()#situation or remaining stars
    step = getattr(state, "step", 0)
    return (agent_pos, targets, step)


def bfs(initial_state):
    frontier = Queue()
    frontier.put((initial_state, []))  #1. state, 2. list of actions(path)
    explored = {create_bfs_key(initial_state)}  # Stores the unique key of visited states

    while not frontier.empty():
        current_state, path_to_current = frontier.get()

        if current_state.is_goal_state():
            return path_to_current

        # get_successors() returns:(Action, Cost, Next_State)
        for action, cost, next_state in current_state.get_successors(toward_walls=True):
            next_state_key = create_bfs_key(next_state)

            if next_state.is_collision_state():
                continue

            # Check if this unique state  has been seen before
            if next_state_key not in explored:
                new_path = path_to_current + [action]

                # Add unique key to explored set
                explored.add(next_state_key)

                frontier.put((next_state, new_path))

    return []

def state_id(state):
    """
        Generate a unique identifier for each state.
        Used to detect already visited states and avoid loops.
        """
    return (state.get_agent_position(),
            frozenset(state.get_targets_positions()),
            state.get_enemy_cycle() if state.get_enemy_path else 0)


# Dls algorithm

def dls(current, limit, came_from, actions_to, visited):
    """
        Depth-Limited Search (recursive).
        Stops when depth limit is reached or goal is found.

        Parameters:
        -----------
        current : current state being expanded
        limit : maximum depth allowed for this search iteration
        came_from : dictionary tracking parent states (for reconstructing the path)
        actions_to : dictionary storing the action taken to reach each state
        visited : set of visited states to avoid revisiting
        """

    # goal check
    if current.is_goal_state():
        actions = []
        temp = current
        # Reconstruct the path from goal back to start
        while came_from[temp] is not None:
            actions.append(actions_to[temp])
            temp = came_from[temp]
        actions.reverse()
        return actions

    # If maximum depth reached, stop exploring
    if limit <= 0:
        return "cutoff"

    id = state_id(current)

    if id in visited:
        return None
    visited.add(id)

    cutoff_occurred = False

    # Get possible next states and sort them by cost
    successors = current.get_successors()
    successors.sort(key=lambda s: s[1])

    for action, cost, next_state in successors:

        # Skip invalid states
        if next_state.is_collision_state():
            continue

        next_id = state_id(next_state)
        if next_id in visited:
            continue

        came_from[next_state] = current
        actions_to[next_state] = action

        # Recursive call with decrease depth limit
        result = dls(next_state, limit - 1, came_from, actions_to, visited)

        if result == "cutoff":
            cutoff_occurred = True
        elif result is not None:
            return result

        # Backtrack if no solution found along this path
        del came_from[next_state]
        del actions_to[next_state]

    if cutoff_occurred:
        visited.remove(id)
    else:
        return None

# IDS algorithm
def ids(initial_state):
    # Estimate starting depth based on number of targets
    targets_count = len(initial_state.get_targets_positions())

    # 6 move for each state
    estimated_depth = targets_count * 6

    start_depth = max(10, estimated_depth)

    max_depth = start_depth + 20


    depth = start_depth
    while depth < max_depth:

        came_from = {initial_state: None}
        actions_to = {initial_state: None}

        visited = set()

        result = dls(initial_state, depth, came_from, actions_to, visited)

        if result is not None and result != "cutoff":
            return result
        depth += 1

class SearchNode:
    def __init__(self,state,parent=None,action=None):
        self.state = state
        self.parent = parent
        self.action = action
    
    def __eq__(self, other):
        if not isinstance(other, SearchNode):
            return False
        enemy_pos_self = self.state.get_enemy_position()
        enemy_pos_other = other.state.get_enemy_position()
        return (self.state.get_agent_position() == other.state.get_agent_position() and
                set(self.state.get_targets_positions()) == set(other.state.get_targets_positions()) 
                and 
                enemy_pos_self == enemy_pos_other
                )
        
    def __hash__(self):
        enemy_pos = self.state.get_enemy_position()
        return hash((self.state.get_agent_position(), frozenset(self.state.get_targets_positions()),enemy_pos )) 
    
def heuristic(state):
    position = state.get_agent_position()
    targets = state.get_targets_positions()
    if not targets:
        return 0
    points = []
    points.append(position)
    points.extend(targets)
    n = len(points)
    dist = [[] for _ in range(n)]
    for i in range(n):
        x1, y1 = points[i]
        for j in range(n):
            x2, y2 = points[j]
            distance = abs(x1 - x2) + abs(y1 - y2)
            dist[i].append(distance)
    #MST
    key_values = [float('inf')] * n
    key_values[0] = 0
    in_mst = [False] * n
    for _ in range(n):
        min_key = float('inf')
        for v in range(n):
            if not in_mst[v]:
                if key_values[v] < min_key:
                    min_key = key_values[v]
                    u = v
        in_mst[u] = True
        for v in range(n):
            if dist[u][v] > 0 and not in_mst[v] and dist[u][v] < key_values[v]:
                key_values[v] = dist[u][v]
    mst_dist = sum(key_values)
    return (mst_dist + len(targets)) * GRASS_PASSING_COST 

def a_star(state):
    if state.is_goal_state():
        return []
    g_score = {SearchNode(state) : 0}
    x ,y = state.get_grid_size()
    num_targets = len(state.get_targets_positions())
    weight = 1 + (((x * y) * 0.01) + num_targets * 0.1) 
    f_score = {SearchNode(state) : heuristic(state) * weight}
    open_set = []
    id_counter = 0
    heapq.heappush(open_set,(f_score[SearchNode(state)], id_counter, SearchNode(state)))
    id_counter += 1
    visited_states = {}
    actions = []
    current_state = state
    while not current_state.is_goal_state():
        while open_set:
            _ ,_ ,current = heapq.heappop(open_set)
            agent_position = current.state.get_agent_position()
            targets = frozenset(current.state.get_targets_positions())
            enemy_pos = current.state.get_enemy_position()
            state_key = (agent_position ,targets,enemy_pos)
            if state_key in visited_states and g_score[current]>=visited_states[state_key]:
                continue
            visited_states[state_key] = g_score[current]
            if current.state.is_collision_state():
                continue
            if current.state.is_goal_state():
                while current.parent:
                    actions.append(current.action)
                    current = current.parent
                actions.reverse()
                return actions
            for action, cost, neighbor in current.state.get_successors(toward_walls=True):
                if neighbor.is_collision_state():
                    continue
                next_node = SearchNode(neighbor, current, action)
                tentative_g = g_score[current] + cost
                if next_node not in g_score or tentative_g < g_score.get(next_node,float('inf')):
                    g_score[next_node] = tentative_g
                    h = heuristic(neighbor) * weight
                    f_score[next_node] = h + tentative_g
                    heapq.heappush(open_set,(f_score[next_node], id_counter, next_node))
                    id_counter += 1
    return []


if __name__ == "__main__":

    play('hard', a_star, delay=500)

