states = [
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [1, 0, 1, 0],
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [0, 1, 0, 1],
    [1, 0, 1, 1],
    [0, 1, 1, 1]
]

transit = [
    [0, 1, 0],
    [0, 1, 1],
    [2, 3, 0],
    [2, 3, 3],
    [4, 5, 4],
    [4, 5, 1],
    [6, 7, 4],
    [6, 7, 3]
]

goal_state = [0, 1]

initial_state = list(map(int, input("Enter initial state (4 binary digits, space-separated): ").split()))

if initial_state not in states:
    print("Initial state not found in the list of states.")
    exit()

initial_state_index = states.index(initial_state)
seq_action = [0, 1, 2, 1, 1]
current_state = initial_state_index
path_cost = 0
length = len(seq_action)

for action in seq_action:
    try:
        next_state = transit[current_state][action]
        path_cost += 1
        current_state = next_state
    except IndexError:
        print("Action does not exist for the current state.")
        break

print("Final state index:", current_state)
print("Final state:", states[current_state])
print("Final path cost:", path_cost)

if states[current_state] == goal_state:
    print("Reached the goal state!")
else:
    print("Did not reach the goal state.")
