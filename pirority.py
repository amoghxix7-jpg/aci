from queue import PriorityQueue

def uniform_cost_search(graph, start, goal):
    priority_queue = PriorityQueue()
    priority_queue.put((0, start))

    costs = {start: 0}

    path = {}

    visited = set()
    
    while not priority_queue.empty():
        current_cost, current_node = priority_queue.get()
        
        if current_node == goal:
            final_path = []
            while current_node in path:
                final_path.append(current_node)
                current_node = path[current_node]
            final_path.append(start)
            final_path.reverse()
            return final_path, costs[goal]
        
        if current_node not in visited:
            visited.add(current_node)
           
            for neighbor, edge_cost in graph.get(current_node, []):
                total_cost = current_cost + edge_cost
                
                if neighbor not in costs or total_cost < costs[neighbor]:
                    costs[neighbor] = total_cost
                    priority_queue.put((total_cost, neighbor))
                    path[neighbor] = current_node
                    
    return None, float('inf')  


def example_graph():
    return {
        'A': [('B', 1), ('C', 4)],
        'B': [('A', 1), ('C', 2), ('D', 5)],
        'C': [('A', 4), ('B', 2), ('D', 1)],
        'D': [('B', 5), ('C', 1)]
    }

start = 'A'
goal = 'D'

path, cost = uniform_cost_search(example_graph(), start, goal)

print(f"Path: {path}")
print(f"Cost: {cost}")
