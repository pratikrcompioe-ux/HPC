from multiprocessing import Pool, Manager
import os

def dfs_worker(node, visited, shared_graph, depth):
    """Worker function for DFS: dives deep into a branch."""
    if node not in visited:
        print(f"Depth {depth}: Visiting {node} (PID: {os.getpid()})")
        visited.append(node)
        
        for neighbor in shared_graph.get(node, []):
            if neighbor not in visited:
                dfs_worker(neighbor, visited, shared_graph, depth + 1)

def parallel_dfs():
    # 1. Setup Shared Memory
    manager = Manager()
    shared_graph = manager.dict()
    shared_visited = manager.list()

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
    
    print(f"\nDepth 0: Visiting {start_node} (Main Process)")
    shared_visited.append(start_node)
    
    branches = [n for n in shared_graph.get(start_node, []) if n not in shared_visited]
    
    # Start one process per main branch
    with Pool(processes=len(branches)) as pool:
        tasks = [(n, shared_visited, shared_graph, 1) for n in branches]
        pool.starmap(dfs_worker, tasks)

if __name__ == "__main__":
    parallel_dfs()