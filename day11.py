# Reshape array
# import numpy as np 
# arr = np.arange(12)
# up_arr = np.reshape(arr,(3,4))
# print(up_arr)

# arr1=np.arange(24)
# up_arr1=np.reshape(arr1,(4,6))
# print(up_arr1)

# arr1=np.arange(24)
# up_arr1=np.reshape(arr1,(3*2*4))
# print(up_arr1)


# Flatten- make 2d ,  3d in 1d

# import numpy as np 
# arr = np.arange(12).reshape(3,4)
# print(arr)
# up_arr = arr.flatten()
# arr[0] = 100
# print(arr)
# print(up_arr)

# Ravel - makes orginal data in 1D
# # 2D
# import numpy as np 
# arr = np.arange(14).reshape(7,2)
# up_arr = arr.ravel()
# print(up_arr)

# 3D
# arr = np.arange(16).reshape(2*2*4)
# up_arr = arr.ravel()
# print(up_arr)

# Ravel and flatten
# in updation flatten change only flatten that is orignial data but Ravel happens in both previos and new one data

# transpose
# import numpy as np
# arr = np.arange(12).reshape(3,4)
# print(arr)
# up_arr = arr.T
# print(up_arr)

# Slicing for 1D
import numpy as np 
# arr = np.arange(12)
# print(arr)
# up_arr = arr[:3]
# print(up_arr)

# For 2D

# arr = np.arange(12).reshape(4,3)
# print(arr)
# up_arr = arr[:,-1]
# print(up_arr)

# Slicing for 3D
# arr = np.arange(24).reshape(2,2,6)?
# up_arr = arr[]

# While Loop for 1D

# import numpy as np 
# arr = np.arange(12)
# i = 0 
# while i < len(arr):
#     print(arr[i] , end = " ")
#     i += 1

# for 2D
import numpy as np 
arr1=np.arange(12).reshape(3,4)
i=0
j=0
while i<len(arr1):
    j=0
    while j<len(arr1[i]):
        print(arr1[i][j],end=" ")
        j+=1
    print()
    i+=1