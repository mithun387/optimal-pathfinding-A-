# Any import statements

import heapq
# Any global variable

expanded_set1=set()
expanded_state=set()
# Heuristic Function
def heuristicFn(state, goal):
    #FILL

    return abs(state[0] - goal[0]) + abs(state[1] - goal[1])
    
# Fringe list manager (priority queue with heapq)
def addToFringe(fringe, new_entry):
    #FILL
    heapq.heappush(fringe, new_entry)

# A* function: Only selects the next node to expand based on the fringe
def nextPartialPlanAStar(fringe):
    #FILL
    # Dummy values
    
    f_cost = 0
    g_cost = 0 
    
    
    path = []
    prev_direction = ""
    while fringe:
        f_cost, g_cost, current_state, path, prev_direction = heapq.heappop(fringe)
        
        # If the current state has already been expanded, skip it
        if current_state in expanded_set1:
            continue
        
        # Mark this state as expanded
        else:
            expanded_set1.add(current_state)
        
        # Return the selected node for expansion
        return f_cost, g_cost, current_state, path, prev_direction

    return None  # If no nodes left to expand 
   
    