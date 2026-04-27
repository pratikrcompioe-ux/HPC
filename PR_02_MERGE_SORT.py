import time
from multiprocessing import Pool, cpu_count

def merge(left, right):
    """
    Standard merge function to combine two sorted lists into one.
    """
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# --- Sequential Merge Sort ---
def merge_sort(arr, depth=0):
    if len(arr) <= 1:
        return arr
    
    # Visualizing the splitting process
    indent = "  " * depth
    mid = len(arr) // 2
    print(f"{indent}Splitting: {arr} -> {arr[:mid]} and {arr[mid:]}")
    
    left = merge_sort(arr[:mid], depth + 1)
    right = merge_sort(arr[mid:], depth + 1)
    
    merged_arr = merge(left, right)
    print(f"{indent}Merged: {left} + {right} -> {merged_arr}")
    return merged_arr

# --- Parallel Merge Sort ---
def parallel_merge_sort(arr):
    if len(arr) <= 1:
        return arr

    if len(arr) <= 2:
        return merge_sort(arr)

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    print(f"Parallel Splitting: {arr} into {left_half} and {right_half}")

    # Create a pool of 2 processes to handle the two halves
    with Pool(2) as p:
        # p.map distributes the work to separate CPU cores
        sorted_halves = p.map(parallel_merge_sort, [left_half, right_half])
    
    merged_arr = merge(sorted_halves[0], sorted_halves[1])
    print(f"Parallel Merged result: {merged_arr}")
    return merged_arr

if __name__ == "__main__":
    user_input = input("Enter numbers for Merge Sort separated by space: ")
    arr = [int(x) for x in user_input.split()]
    
    # 1. Measuring Sequential Performance
    print("\n--- RUNNING SEQUENTIAL MERGE SORT ---")
    start_seq = time.time()
    res_seq = merge_sort(arr.copy())
    print(f"\nSequential Final Result: {res_seq}")
    print(f"Sequential Time: {time.time() - start_seq:.6f}s")

    # 2. Measuring Parallel Performance
    print("\n--- RUNNING PARALLEL MERGE SORT ---")
    start_par = time.time()
    res_par = parallel_merge_sort(arr.copy())
    print(f"\nParallel Final Result: {res_par}")
    print(f"Parallel Time: {time.time() - start_par:.6f}s")