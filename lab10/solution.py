import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    arr = np.arange(rows * columns)
    return arr.reshape(rows, columns).tolist()
