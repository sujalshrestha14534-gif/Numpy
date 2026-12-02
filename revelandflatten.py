#ravel changes the original one whereas flatten provides the copy
import numpy as np
arr_2d=np.array([[1,2,3],[34,56,78]])
print(arr_2d.ravel())
print(arr_2d)
print(arr_2d.flatten())
print(arr_2d)