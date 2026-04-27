import time
from multiprocessing import Pool, cpu_count

# --- Sequential Bubble Sort ---
def bubble_sort(arr):
    n = len(arr)
    print(f"Initial Array: {arr}")
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        print(f"Iteration {i + 1}: {arr}")
        if not swapped:
            print("No swaps occurred, array is sorted.")
            break
    return arr

def compare_swap(pair):
    a, b = pair
    return (min(a, b), max(a, b))

# --- Parallel Bubble Sort ---
def parallel_bubble_sort(arr):
    n = len(arr)
    print(f"\nInitial Array for Parallel: {arr}")
    for i in range(n):
        pairs = []
        # Create pairs for odd-even sorting 
        start = 0 if i % 2 == 0 else 1
        phase_name = "Even" if i % 2 == 0 else "Odd"
        
        for j in range(start, n - 1, 2):
            pairs.append((arr[j], arr[j + 1]))
            
        if pairs:
            with Pool(cpu_count()) as p:
                results = p.map(compare_swap, pairs)
            
            # Put back sorted pairs into array
            idx = 0
            for j in range(start, n - 1, 2):
                arr[j], arr[j + 1] = results[idx]
                idx += 1
        
        print(f"Phase {i + 1} ({phase_name}): {arr}")
    return arr

if __name__ == "__main__":
    user_input = input("Enter numbers for Bubble Sort separated by space: ")
    arr = [int(x) for x in user_input.split()]
    
    # 1. Measuring Sequential Performance
    print("\n--- RUNNING SEQUENTIAL BUBBLE SORT ---")
    start_seq = time.time()
    res_seq = bubble_sort(arr.copy())
    print(f"Sequential Result: {res_seq}")
    print(f"Sequential Time: {time.time() - start_seq:.6f}s")

    # 2. Measuring Parallel Performance
    print("\n--- RUNNING PARALLEL BUBBLE SORT ---")
    start_par = time.time()
    res_par = parallel_bubble_sort(arr.copy())
    print(f"Parallel Result: {res_par}")
    print(f"Parallel Time: {time.time() - start_par:.6f}s")