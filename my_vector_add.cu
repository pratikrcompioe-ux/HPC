#include <iostream>
#include <cuda_runtime.h>

int main() {
    int N;
    std::cout << "Enter the number of elements: ";
    std::cin >> N;

    size_t size = N * sizeof(int);

    // 1. Allocate & Initialize Host Memory (CPU) [cite: 32, 34]
    int *h_A = (int*)malloc(size);
    int *h_B = (int*)malloc(size);
    int *h_C = (int*)malloc(size);

    std::cout << "Enter elements for Vector A: ";
    for(int i=0; i<N; i++) std::cin >> h_A[i];

    std::cout << "Enter elements for Vector B: ";
    for(int i=0; i<N; i++) std::cin >> h_B[i];

    // 2. Allocate Device Memory (GPU) [cite: 36, 37]
    int *d_A, *d_B, *d_C;
    cudaMalloc(&d_A, size);
    cudaMalloc(&d_B, size);
    cudaMalloc(&d_C, size);

    // 3. Copy data from Host to Device [cite: 38, 39]
    cudaMemcpy(d_A, h_A, size, cudaMemcpyHostToDevice);
    cudaMemcpy(d_B, h_B, size, cudaMemcpyHostToDevice);

    // 4. Launch Kernel [cite: 40, 42]
    // 256 threads per block is a common standard
    int threads = 256;
    int blocks = (N + threads - 1) / threads; 
    addVectors<<<blocks, threads>>>(d_A, d_B, d_C, N);

    // 5. Copy Result back to Host [cite: 43, 44]
    cudaMemcpy(h_C, d_C, size, cudaMemcpyDeviceToHost);

    // Show Results
    std::cout << "Resulting Vector C: ";
    for(int i=0; i<N; i++) std::cout << h_C[i] << " ";
    std::cout << std::endl;

    // 6. Cleanup [cite: 48-51]
    cudaFree(d_A); cudaFree(d_B); cudaFree(d_C);
    free(h_A); free(h_B); free(h_C);

    return 0;
}