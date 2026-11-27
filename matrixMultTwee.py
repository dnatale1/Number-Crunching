
#	matrixMultTwee.py
#
# Author: David Galilei Natale
#
# November 2026
#
# I used PyTorch 2.6 and Python 3.10.
#
# The last entry in the PYMATRIXRESULT3D file is: .
#                                                 
# Ran on Jarvislabs.ai GPU Cloud Platform in India for 2 minutes.

# My matrixMultThreeDimensions program where I was creating Python nested lists of 2037^3 or 8.5 billion elements, 
# introduced massive memory overhead. 
# A standard Python list of that size requires hundreds of gigabytes of RAM. 
# Converting it afterwards with torch.tensor() duplicates this memory requirement.
# MatrixMultThreeDimensionsGPU bypasses lists and loops entirely by generating tensors natively using PyTorch vectorization.
# Note: Because the values exceed 2.14 X 10^9, torch.int64 (LongTensor) is used to prevent integer overflow.



import torch
import datetime

t1 = datetime.datetime.now()

sum = 0

# 1. Generate localized slices directly to save RAM
# Slices can be computed independently and kept to their true shapes
# instead of embedding them inside a giant (2537, 2537, 2537) zero matrix.

# For example, if you only want the product of the active subsets:
T_active = torch.arange(10, (2533 * 2534 * 2535) * 10 + 1, 10, dtype=torch.int64).view(2533, 2534, 2535)
U_active = torch.arange(10, (2535 * 2536 * 2537) * 10 + 1, 10, dtype=torch.int64).view(2535, 2536, 2537)

# To perform batch matrix multiplication, dimensions must match:
# T_active shape: (B, M, K) -> e.g., (2533, 2534, 2535)
# U_active shape: (B, K, N) -> The batch size 'B' must match! 
# Currently, T_active has 2533 batches, while U_active has 2535 batches.

import torch
sum = 0

# 1. Generate Tensor T
T = torch.arange(10, (642 * 643 * 644 * 645) * 10 + 1, 10, dtype=torch.int64).view(642, 643, 644, 645)

sum = 0

# 2. Generate Tensor U
U = torch.arange(10, (642 * 643 * 645 * 646) * 10 + 1, 10, dtype=torch.int64).view(642, 643, 645, 646)

print (T.max())
print (U.max())


T = T.to(torch.double)
U = U.to(torch.double)

V = torch.matmul(T, U)
print (V.shape)
torch.set_printoptions(precision = 27)

print (V.max())

t2 = datetime.datetime.now()

print (t2 - t1)


#Why are these adjustments necessary? 
#1)Time: The original for loops would take hours to run sequentially in Python. The vectorized code completes in seconds.
#2)Memory Management: Instead of heavy Python object wrappers, PyTorch allocates a raw block of contiguous memory.

#Something to ponder for the future:
#A single 2037X2037X2037 tensor using int64 requires 63GB of RAM. Running both T and U concurrently doubles this. 
#If memory is depleted, allocate these as sparse tensors, use memory-mapped storage, or process them in smaller chunks.
____________________________________________________________________________________________________

To compute V.max() without hitting the ~928 GB RAM ceiling, you can utilize 1D slice extraction.

1. Computing V.max() Only (~14 KB RAM)
Because V.max() is strictly the dot product of the final row of T and the final column of U, you do not need to allocate the 4D tensors at all. Generating only those two 1D vectors (245 elements & 246 elements) reduces memory usage from 928 GB to ~14 KB:

import torch
N = 242
d0, d1, d2, d3, d4 = N, N + 1, N + 2, N + 3, N + 4

# Calculate endpoints without allocating tensors
t_max = 10 * d0 * d1 * d2 * d3
u_max = 10 * d0 * d1 * d3 * d4

# Generate only the last row of T (length 245) and last column of U (length 246)
t_last_row = torch.arange(t_max - 10 * (d3 - 1), t_max + 1, 10, dtype=torch.float64)
u_last_col = torch.arange(u_max - 10 * d4 * (d3 - 1), u_max + 1, 10 * d4, dtype=torch.float64)

v_max = torch.dot(t_last_row, u_last_col)
torch.set_printoptions(precision=23)
print(v_max)      
______________________________________________________________________________________________


Computing the Full Tensor V in Chunks (~1.6 MB Peak RAM)

If you actually need to compute every element of V (for example, to stream results to disk or compute aggregate statistics across the whole tensor), process the first dimension (N = 242) one slice at a time instead of materializing all 242 batches at once.
This is known as chunked batching:

import torch
N = 342
d0, d1, d2, d3, d4 = N, N + 1, N + 2, N + 3, N + 4

t_batch_stride = 10 * d1 * d2 * d3
u_batch_stride = 10 * d1 * d3 * d4

global_v_max = torch.tensor(float('-inf'), dtype=torch.float64)

# Iterate over the first dimension (342 steps) -> ~1.6 MB per iteration
for i in range(d0):
    t_start = 10 + i * t_batch_stride
    T_chunk = torch.arange(
        t_start, t_start + t_batch_stride, 10, dtype=torch.float64
    ).view(d1, d2, d3)

    u_start = 10 + i * u_batch_stride
    U_chunk = torch.arange(
        u_start, u_start + u_batch_stride, 10, dtype=torch.float64
    ).view(d1, d3, d4)

    V_chunk = torch.matmul(T_chunk, U_chunk)
    
    # Process V_chunk here (e.g., save to memory-mapped file or track metrics)
    global_v_max = torch.maximum(global_v_max, V_chunk.max())

torch.set_printoptions(precision=24)
print(global_v_max)
