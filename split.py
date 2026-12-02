import numpy as np
arr=np.array([10,20,30,40,50,60])
arr1 = np.array([[1, 2],
                [3, 4],
                [5, 6],
                [7, 8]])
print(np.split(arr,3))
print(np.hsplit(arr,2))
print(np.vsplit(arr1,2))