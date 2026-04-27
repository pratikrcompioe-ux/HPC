#include <iostream>
#include <vector>
#include <omp.h>
#include <climits>
#include <iomanip>

using namespace std;

/**
 * Assignment 3: Implement Min, Max, Sum and Average operations using Parallel Reduction
 */

int main() {
    int n = 10000000; 
    vector<int> arr(n);
    
    for(int i = 0; i < n; i++) {
        arr[i] = rand() % 1000 + 1; 
    }

    // --- SEQUENTIAL EXECUTION ---
    int s_min = INT_MAX, s_max = INT_MIN;
    long long s_sum = 0;
    
    double start_time = omp_get_wtime(); 
    for(int i = 0; i < n; i++) {
        if(arr[i] < s_min) s_min = arr[i];
        if(arr[i] > s_max) s_max = arr[i];
        s_sum += arr[i];
    }
    double s_avg = (double)s_sum / n; // Sequential Average calculation
    double end_time = omp_get_wtime();
    double seq_time = end_time - start_time;

    // --- PARALLEL EXECUTION (OpenMP) --- 
    int p_min = INT_MAX, p_max = INT_MIN;
    long long p_sum = 0;

    start_time = omp_get_wtime();
    // Use reduction clause to divide work among threads 
    #pragma omp parallel for reduction(min:p_min) reduction(max:p_max) reduction(+:p_sum)
    for(int i = 0; i < n; i++) {
        if(arr[i] < p_min) p_min = arr[i]; 
        if(arr[i] > p_max) p_max = arr[i]; 
        p_sum += arr[i];                  
    }
    double p_avg = (double)p_sum / n; // Parallel Average calculation 
    end_time = omp_get_wtime();
    double par_time = end_time - start_time;

    // Output results 
    cout << fixed << setprecision(6);
    cout << "--- Performance Comparison ---" << endl;
    cout << "Sequential Time: " << seq_time << " seconds" << endl;
    cout << "Parallel Time:   " << par_time << " seconds" << endl;
    cout << "Speedup:         " << seq_time / par_time << "x" << endl;
    cout << "Efficiency:      " << (seq_time / par_time) / omp_get_max_threads() << endl;
    
    cout << "\n--- Verified Results (Parallel) ---" << endl;
    cout << "Min:     " << p_min << endl; 
    cout << "Max:     " << p_max << endl; 
    cout << "Sum:     " << p_sum << endl; 
    cout << "Average: " << setprecision(2) << p_avg << endl; 

    return 0;
}