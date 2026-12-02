import numpy as np
arr1=np.array([34,34,56,67])
arr2=np.array([4,56,76])
new_array=np.concatenate((arr1,arr2),axis=0)
print(new_array)