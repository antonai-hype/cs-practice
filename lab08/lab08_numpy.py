import numpy as np

hours = np.arange(0, 22, 3)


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


line = np.linspace(0, 1, 5)
print(line)


zeros = np.zeros(6, dtype=int)
print(zeros)


unknown_table = np.full((2, 3), -1)
print(unknown_table)

identity = np.eye(3,3)
print(identity)

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print(temperatures.shape)
print(temperatures.ndim)
print(temperatures.size)
print(temperatures[1, 2])
print(temperatures[0, :])
print(temperatures[:, 3])

print(temperatures[0:2, 1:4])
print(temperatures[0:2, 1:3])


matrix = np.arange(1, 26).reshape(5, 5)
print(matrix[0:3])
print(matrix[0:3].shape)
print(matrix[3:6])
print(matrix[3:6].shape)
print(matrix[0:6 ,0:2])
print(matrix[0:6 ,0:2].shape)
print(matrix[1:4, 2:5])
print(matrix[1:4, 2:5].shape)
print(matrix[3:5, 3:5])
print(matrix[3:5, 3:5].shape)



vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1

print(changed_hours)
print(hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print(changed_matrix)
print(matrix)


numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T
print(numbers.shape)
print(table.shape)
print(transposed.shape)

# Метод copy() создает независимую копию массива,
# чтобы при изменении копии исходный массив не изменялся.


# reshape(3, 4) работает, потому что 3 * 4 = 12.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 = 15,
# а исходный массив содержит только 12 элементов.