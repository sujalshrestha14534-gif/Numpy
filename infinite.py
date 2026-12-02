# To check the presence of infinite numbers
import numpy as np
arr=np.array([10,20,30,np.inf,-np.inf])
print(np.isinf(arr))
cleared_arr=np.nan_to_num(arr,posinf=1000,neginf=-1000)
print(cleared_arr)
print(np.isinf(cleared_arr))