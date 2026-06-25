# List in 1D
# l = [1, 2, 3, 4, 5]
# print(l)

# # Arr 1D
# from copy import replace

# import numpy as np 
# arr = np.array(l)
# # print(arr)

# # 2D List
# l2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# print(l2)
# print(l2[0][0]) # 1
# print(l2[0][1]) # 2
# print(l2[1][0]) # 4
# print(l2[1][1]) # 5
# # Replace 4 with 100
# l2[1][0] = 100
# print(l2)

# 2D Arr
# arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# # print(arr2)
# # print(arr2[0][0]) # 1
# # print(arr2[0][1]) # 2
# # print(arr2[1][0]) # 4
# # print(arr2[1][1]) # 5
# # Replace 4 with 100
# arr2[1][0] = 100
# print(arr2)

# # list
# l = [1,2,3]
# lm = l*2
# print(lm)

# # array
# import numpy as np
# arr = np.array(l)
# # arrm = arr*2
# # print(arrm)

# # comparsion
# import numpy as np
# import time
 
 
# # list
# start = time.time()
# l = [i for i in range(1000000)]
# print("list output:",time.time() - start)
 
# # array
# start = time.time()
# arr = np.array(1000000)*2
# print("array output:",time.time() - start)
 
    # Zeroes array 1D
# import numpy as np
# arr = np.zeros(5)+10
# print(arr)  

# # Zeroes array 2D

# arr2 = np.ones((2, 3))+5
# print(arr2)

# Full

from random import Random

import numpy as np
# arr = np.full((2),3)
# print(arr)

# arr = np.full((2, 3), 3)
# print(arr)

# arr = np.zeros((2, 3))+6
# print(arr)

# arr = np.full((2, 3), 1)
# print(arr)

# Random for 1D
# arr = np.random.rand(5)
# print(arr)

# # Random for 2D
# arr2 = np.random.rand(2, 3)
# print(arr2)

# arange for 1D
# import numpy as np
# arr = np.arange(5)
# print(arr)

# arange for 2D
# # arr2 = np.arange(0,10,2)    

# # vector 1d list 
# l = [1, 2, 3]
# print(l)

# # vector 1d array
# arr = np.array(l)
# print(arr)

# # matirx 2d list
# l2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# print(l2)

# # matirx 2d array
# arr2 = np.array(l2)
# print(arr2)

# # tensor 3d list
# l3 = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[10, 11, 12], [13, 14, 15], [16, 17, 18]]]
# print(l3)

# # twnsor 3d array
# arr3 = np.array(l3)
# print(arr3)

# Array prpoerties

import numpy as np
arr = np.arange(12).reshape(3,4)
print("shape:", np.shape(arr))
print("size:", np.size(arr))
print("ndim:", np.ndim(arr))    
print("dtype:", arr.(dtype))