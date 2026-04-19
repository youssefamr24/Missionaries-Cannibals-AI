from search import breadth_first_search

def print_solution(solution):
    path = []
    while solution:
        path.append(solution)
        solution = solution.parent
    
    for i, state in enumerate(reversed(path)):
        boat_pos = "LEFT" if state.boat == 1 else "RIGHT"
        print(f"Step {i}: M:{state.m_left} C:{state.c_left} | Boat: {boat_pos} | M:{state.m_right} C:{state.c_right}")

if __name__ == "__main__":
    print("Solving Missionaries and Cannibals using BFS...")
    result = breadth_first_search()
    if result:
        print_solution(result)
    else:
        print("No solution found.")