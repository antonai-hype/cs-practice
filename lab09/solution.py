import numpy as np
from pprint import pprint

def  make_hours()-> list[int]:
    
    mass = np.arange(0, 22, 3)
    
    return mass

def vector_report(values: list[float])->dict:
    values = np.asarray(values, dtype=float)
    
    return {
        'third': values[2],
        'last': values[-1],
        'middle': values[2: 6].tolist(),
        'every_second': values[0:6:2].tolist(),
        "reversed": values[7:0:-1].tolist()
    } 

def change_vector(values):
    val_copy = np.asarray(values, dtype=float).copy()
    val_copy[2:4] = 99
    val_copy[::2] = -1
    return val_copy

def cap_above(values, limit):
    val_cop = np.asarray(values, dtype=float).copy()
    val_cop[val_cop > limit] = limit
    return val_cop.tolist()

def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    arr = np.asarray(values, dtype=float)
    return (arr * 9 / 5 + 32).tolist()

values = [0, 3, 6, 9, 12, 15, 18, 21]
vector = make_hours()
vector_new = change_vector(vector)
val_cop = cap_above(vector, 10)

print(val_cop)  
print(vector)
print(vector_new)
pprint(vector_report([0, 3, 6, 9, 12, 15, 18, 21]))
print(celsius_to_fahrenheit([0, 20, 100]))
