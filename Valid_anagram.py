from numpy import *

one = array([1, 3, 5, 6, 5])

two = array([[1, 3, 5], [1, 4, 6], [1, 5, 6]])
two1 = array([[1, 3, 5], [1, 4, 6], [1, 5, 6]])

three = array([[[1, 4], [3, 5], [2, 4]], [[5, 6], [3, 6], [2, 3]]])
print(f"{one}\n\n{two}\n\n{three}")
print(two*two1)