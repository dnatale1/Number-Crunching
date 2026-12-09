
#	matrixMult7GPU.py
#
# Author: David Galilei Natale
#
# December 2026
#
# This program multiplies two 2-dimensional matrices in tensor form.
# The requirements are the number of columns in tensor1 must equal
# the number of rows in tensor2.
#
# I used PyTorch 2.6 and Python 3.10.
#
# The last entry in the PYMATRIXRESULT file is: 5,420,470,763,150,984,080,739,270,656.
#
# Ran on Jarvislabs.ai GPU Cloud Platform in India for 30 minutes.


import torch
import datetime

t1 = datetime.datetime.now()

sum = 0

# 1. Generate Tensor T
T = torch.zeros((161072, 161072), dtype=torch.int64)
elements_A = 161068 * 161069

# Create a flattened sequence [10, 20, 30, ...] and reshape it to fit the slice
seq_A = torch.arange(10, elements_A * 10 + 1, 10, dtype=torch.int64).view(161068, 161069)
T[:161068, :161069] = seq_A


sum = 0

# 2. Generate Tensor U
U = torch.zeros((161072, 161072), dtype=torch.int64)
elements_B = 161069 * 161072

# Create the sequence for B and reshape it to fit the slice
seq_B = torch.arange(10, elements_B * 10 + 1, 10, dtype=torch.int64).view(161069, 161072)
U[:161069, :161072] = seq_B


#outFile1 = open('PYMATRIX1', 'w')
#for m in T:
	#outFile1.write(str(m))
#outFile1.close()

HighestValueMatrix1 = T.max()

print ('Highest Value Matrix 1: ', HighestValueMatrix1)

#outFile2 = open('PYMATRIX2', 'w')
#for n in U:
	#outFile2.write(str(n))
#outFile2.close()

HighestValueMatrix2 = U.max()

print ('Highest Value Matrix 2: ', HighestValueMatrix2)

T = T.to(torch.double)
U = U.to(torch.double)

V = torch.mm(T, U)

torch.set_printoptions(precision = 27)

#outFile3 = open('PYMATRIXRESULT','w')
#for r in V:
	#outFile3.write(str(r))
#outFile3.close()

HighestValue = V.max()

print ('Highest Value: ', HighestValue)

t2 = datetime.datetime.now()

print (t2 - t1)


