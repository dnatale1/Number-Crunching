
#	matrixMultThreeFourDimensionsGPU.py
#
# Author: David Galilei Natale
#
# November 2026
#
# This program multiplies two 4-dimensional matrices in tensor form.
# The requirements are the numbers in the 1st axis (batch dimension)
# and 2nd axis (head dimension) must match for both tensors.
#
# Also the values in the 4th dimension for tensor1 and
# 3rd dimension for tensor2 must be equivalent.
# 
# [B, H, M, K] X [B, H, K, R] = [B, H, M, R]
#
# I used PyTorch 2.6 and Python 3.10.
#
# The last entry in the PYMATRIXRESULT4D file is: 6,725,590,603,729,662,713,528,320.
#                                                 
# Ran on Jarvislabs.ai GPU Cloud Platform in India for 1 minute.


import torch
import datetime

t1 = datetime.datetime.now()

sum = 0

# 1. Generate Tensor T
T = torch.zeros((347, 347, 347, 347), dtype=torch.int64)
elements_A = 342 * 343 * 344 * 345

# Create a flattened sequence [10, 20, 30, ...] and reshape it to fit the slice
seq_A = torch.arange(10, elements_A * 10 + 1, 10, dtype=torch.int64).view(342, 343, 344, 345)
T[:342, :343, :344, :345] = seq_A


sum = 0

# 2. Generate Tensor U
U = torch.zeros((347, 347, 347, 347), dtype=torch.int64)
elements_B = 342 * 343 * 345 * 346

# Create the sequence for B and reshape it to fit the slice
seq_B = torch.arange(10, elements_B * 10 + 1, 10, dtype=torch.int64).view(342, 343, 345, 346)
U[:342, :343, :345, :346] = seq_B


outFile1 = open('PYMATRIX14D', 'w')
for m in T:
	outFile1.write(str(m))
outFile1.close()

HighestValueMatrix1 = T.max()

print ('Highest Value Matrix 1: ', HighestValueMatrix1)

outFile2 = open('PYMATRIX24D', 'w')
for n in U:
	outFile2.write(str(n))
outFile2.close()

HighestValueMatrix2 = U.max()

print ('Highest Value Matrix 2: ', HighestValueMatrix2)


T = T.to(torch.double)
U = U.to(torch.double)

V = torch.matmul(T, U)
print (V.shape)

torch.set_printoptions(precision = 24)

outFile3 = open('PYMATRIXRESULT4D','w')
for r in V:
	outFile3.write(str(r))
outFile3.close()

HighestValue = V.max()

print ('Highest Value: ', HighestValue)

t2 = datetime.datetime.now()

print (t2 - t1)

