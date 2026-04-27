from multiprocessing import Pool, Manager
import os

def process_node_bfs(node, visited, shared_graph):
    """Worker function for BFS: finds unvisited neighbors."""
    new_neighbors = []
    # Use .get() to avoid errors if a node has no listed neighbors
    neighbors = shared_graph.get(node, [])
    for neighbor in neighbors:
        if neighbor not in visited:
            new_neighbors.append(neighbor)
    return new_neighbors

def parallel_bfs():
    # 1. Setup Shared Memory
    manager = Manager()
    shared_graph = manager.dict()
    visited = manager.list()
    
    # 2. Take Graph Input
    print("--- Build Your Graph ---")
    print("Format: node:n1,n2 (Example: a:b,c). Type 'done' to finish.")
    while True:
        entry = input("Entry: ").strip()
        if entry.lower() == 'done': break
        try:
            node, neighbors = entry.split(':')
            shared_graph[node.strip()] = [n.strip() for n in neighbors.split(',')]
        except ValueError:
            print("Error: Use the format node:n1,n2")

    start_node = input("\nEnter the starting node: ").strip()
    visited.append(start_node)
    queue = [start_node]
    level = 0
    
    print("\n--- Parallel BFS Traversal ---")
    
    while queue:
        print(f"Level {level}: {queue}")
        
        # 3. Parallel Execution using starmap (handles multiple arguments)
        with Pool() as pool:
            # We pass (node, visited_list, graph_dict) for every node in the current queue
            tasks = [(node, visited, shared_graph) for node in queue]
            results = pool.starmap(process_node_bfs, tasks)
        
        # 4. Update for the next level
        next_queue = []
        for neighbors_found in results:
            for n in neighbors_found:
                if n not in visited:
                    visited.append(n)
                    next_queue.append(n)
        
        queue = list(set(next_queue)) # Use set to remove duplicate neighbors found by different cores
        level += 1

if __name__ == "__main__":
    parallel_bfs()