import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    arr = np.arange(rows * columns)
    return arr.reshape(rows, columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.asarray(matrix, dtype=float)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector):
    A = np.asarray(matrix, dtype=float)
    b = np.asarray(vector, dtype=float)
    return (A @ b).tolist()


def matrix_multiply(left, right):
    A = np.asarray(left, dtype=float)
    B = np.asarray(right, dtype=float)
    return (A @ B).tolist()


def transpose_matrix(matrix):
    arr = np.asarray(matrix, dtype=float)
    return arr.T.tolist()


def solve_system(matrix, vector):
    A = np.asarray(matrix, dtype=float)
    b = np.asarray(vector, dtype=float)
    x = np.linalg.solve(A, b)
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor):
    arr = np.asarray(tensor, dtype=float)
    return arr.mean(axis=-1).tolist()


def point_distance(first, second):
    a = np.asarray(first, dtype=float)
    b = np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(a - b)), 6)

matrix = make_table(3, 4)
print(make_table(3, 4))
print(rectangle(matrix, 0, 2, 1, 3))
print(replace_rectangle(matrix, 0, 2, 1, 3, 99))
print(matrix_vector_product([[1, 2], [3, 4]], [5, 6]))
print(matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
print(transpose_matrix([[1, 2, 3], [4, 5, 6]]))
print(solve_system([[2, 1], [1, -1]], [7, 1]))
print(tensor_channel_mean([[[10, 20, 30], [30, 60, 90]]]))
print(point_distance([0, 0], [3, 4]))