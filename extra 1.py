import math
import random

def euclidean_distance(state1, state2):
    """
    Calculate the Euclidean distance between two states.
    
    Parameters:
    state1, state2: Tuples representing coordinates in multi-dimensional space.
    
    Returns:
    The Euclidean distance between state1 and state2.
    """
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(state1, state2)))

def simulated_annealing(initial_state, objective_function, neighbor_function, temperature_function, num_of_iterations):
    
    current_state = initial_state
    current_value = objective_function(current_state)
    best_state = current_state
    best_value = current_value
    
    for iteration in range(num_of_iterations):
        temperature = temperature_function(iteration)

        neighbor = neighbor_function(current_state)
        neighbor_value = objective_function(neighbor)

        energy_value = current_value - neighbor_value

        if neighbor_value < current_value:
            acceptance_probability = 1.0
        else:
            acceptance_probability = math.exp(energy_value / temperature)

        if random.random() < acceptance_probability:
            change_in_state = euclidean_distance(current_state, neighbor)
            current_state = neighbor
            current_value = neighbor_value

            if current_value < best_value:
                best_state = current_state
                best_value = current_value
        else:
            change_in_state = 0

        print(f"Iteration: {iteration + 1}, State: {current_state}, Objective Function Value: {current_value}, Energy Value: {energy_value}, Change in State: {change_in_state}")
    
    return best_state, best_value

def objective_function(state):
    return euclidean_distance(state, (0, 0))

def neighbor_function(state):
    return tuple(x + random.uniform(-1, 1) for x in state)

def temperature_function(iteration):
    initial_temperature = 200
    final_temperature = 1
    return initial_temperature - (initial_temperature - final_temperature) * (iteration / num_of_iterations)

# Main execution
initial_state = (5, 0) 
num_of_iterations = 1000 

# Calculate initial objective function value
initial_value = objective_function(initial_state)
print(f"Initial state: {initial_state}, Initial objective function value: {initial_value}")

# Run simulated annealing
best_state, best_value = simulated_annealing(initial_state, objective_function, neighbor_function, temperature_function, num_of_iterations)

# Print final best state and value
print(f"\nBest state: {best_state}, Best value: {best_value}")
