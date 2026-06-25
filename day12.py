# sort

# 1D
# import numpy as np
# arr = np.array([10,20,30,40,50,7,5])
# print(arr)
# arr_s = np.sort(arr)
# print(arr_s)

# 2D
# axis 0 - cols 
# axis 1 - Rows
# import numpy as np 
# arr = np.array([[5,60,20],[20,90,4]])
# print(arr)
# arr_s = np.sort(arr,axis = 0)
# print(arr_s)

# import numpy as np
# arr = np.array([[2,10,95],[5,60,45]])
# print(arr)
# arr_s = np.sort(arr,axis = 0)[::-1] #For descending
# print(arr_s)

# filter
# 1D
# import numpy as np
# arr = np.array([10,20,30,4,5,2,1,8])
# print(arr)
# arr_f = arr[arr<40]
# print(arr_f)

# # Fancy indexing 
# import numpy as np
# arr = np.array([10,20,30,4,5,2,1,8])
# print(arr)
# arr_f = arr[[0,3]] #value at o index and 4 index 
# print(arr_f)


# np.where

# import numpy as np
# arr = np.array([10,20,30,40,50,2,1,80])
# # print(arr)
# # arr_w = np.where(arr<40 ,"true","false")
# # print(arr_w)
# # arr_w = np.where(arr>40,arr+2,arr-2)
# print(arr_w)

# concatenation
# import numpy as np 
# arr1 = ([1,10,54])
# arr2 = ([1,2,3])
# arr1_arr2 = np.concatenate((arr1,arr2))
# print(arr1_arr2)

# # Manually
# arr1_arr2_new = arr1 + arr2
# print(arr1_arr2_new)

#example 2d array concatenate
# import numpy as np
# arr1 = np.array([[10,20,30], [40,50,60]])
# arr2 = np.array([[70,80,90], [100,110,120]])
# print(np.concatenate((arr1,arr2), axis = 0))
# print(np.concatenate((arr1,arr2), axis = 1))


#statistical function
 
import numpy as np
a = np.array([[10,20,30],[40,50,60]])
 
b=np.sum(a)
print(b)
   # Sum of all elements
 
b=np.mean(a)
print(b)
  # Average = Sum of elements / Number of elements
 
b=np.median(a)
print(b)
#Middle value after sorting
 
b=np.min(a)
print(b)
# -> Smallest value in array
 
b=np.max(a)
print(b)
#-> Largest value in array
