#3-1 numpy : 리스트보다 훨씬 빠르게, 반복문 없이 한번에 계산

import numpy as np

a = np.array([1,2,3])
b = np.array([4,5,6])

print(a + b)
print(a * 2)
print(a.mean())
print(np.dot(a,b))

m = np.array([[1,2],[3,4]])
print(m.shape)
print(m @ m)