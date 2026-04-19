from collections import deque
from state import State


def get_successors(current):
    successors = []

    # Possibel moves: (m, c) in the boat
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

    for m, c in moves:
        if current.boat == 1: # moving from left to right
            new_state = State(current.m_left - m , current.c_left - c, 0, current.m_right + m, current.c_right + c)

        # moving from right to left
        else:
            new_state = State(current.m_left + m , current.c_left + c, 1, current.m_right - m, current.c_right - c) 

        if new_state.is_valid():
            new_state.parent = current # Set the parent state for backtracking
            successors.append(new_state)
    return successors
    


def breadth_first_search():
    initial_state = State(3, 3, 1, 0, 0) # Starting with all missionaries and cannibals on the left side
    if initial_state.is_goal():
        return initial_state
    
    fringe = deque([initial_state]) # Queue for BFS [FIFO]
    visited = set() # To keep track of visited states
    visited.add(initial_state)

    while fringe:
        current = fringe.popleft() # Get the first state from the queue
        if current.is_goal():
            return current
        
        for child in get_successors(current):
            if child not in visited:
                visited.add(child)
                fringe.append(child)
    return None # Return None if no solution is found

        


