import numpy as np 
array = np.array([2,4,6,7,8,9])
print(array)
print(array.dtype)

##
array = np.array([2,45,6,74,82,91], dtype = 'int16')
print(array)
print(array.dtype)
print(f"{array.nbytes}bytes")

#boolean
array = np.array([2,45,6,74,0,82,91], dtype = "bool_")
print(array)
print(array.dtype)
print(f"{array.nbytes}bytes")

#dimension(ALL ABOUT [ THIS BRACKETS FOR CHECKING DIMENSIONS])
import numpy as np 
array = np.array([['A', 'B', 'C'],
                 ['D','E','G']])
print(array.ndim)
print(array.shape)

##chain indexing
import numpy as np
array = np.array([[['A', 'B', 'C'],
                 ['D','E','G'],
                 ['N','K','L',]]])
print(array[0][1][2])