# import numpy as np
# arr=np.array([1,4,5,6,4,5])
# print(arr)
# new_arr=np.insert(arr,4,100)
# print(new_arr)
import numpy as np
arr=np.array([[4,5],[5,7]])
print(arr)
new_arr=np.insert(arr,1,[1,2],axis=1)
print(new_arr)
