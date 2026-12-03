import numpy as np

hours = np.arange(0, 22, 3)

print("ДЛЯ HOURS")
print(hours)
print(hours.shape)
print(hours.ndim)
print(hours.size)
print(hours.dtype)
print(hours[2])
print(hours[-1])
print(hours[2:6])
print(hours[0:7:2])
print(hours[::-1])

print("ДЛЯ line")
line = np.linspace(0, 1, 5)
print(line)

zeros = np.zeros(6, dtype=int)
print(zeros)

unknown_table = np.full((2, 3), -1)
print(unknown_table)

identity = np.eye(3,3)
print(identity)



