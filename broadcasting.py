# Broadcasting means performing operations between arrays of different shapes, 
# or between an array and a scalar, when their shapes are compatible
import numpy as np
prices=np.array([23,45,67,89,45])
discount=10
final_prices=prices-(prices*10/100)
print(final_prices)