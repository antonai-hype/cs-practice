import numpy as np
from pprint import pprint

def  make_hours()-> list[int]:
    
    mass = np.arange(0, 22, 3)
    
    return mass

def vector_report(values: list[float])->dict:
    
    return {
        'third': values[2],
        'last': values[-1],
        'middle': values[2: 6].tolist(),
        'every_second': values[0:6:2].tolist(),
        "reversed": values[7:0:-1].tolist()
    } 
def change_vector(values):
    val_copy = values.copy()
    val_copy[2:4] = 99
    val_copy[::2] = -1
    return val_copy
def cap_above(values, limit):
    val_cop = values.copy()
    val_cop [val_copy > limit] = limit
    return val_cop


vector = make_hours
vector_new = change_vector(vector)
print(val_cop)  
print(vector)
print(new_vector)
pprint(vector_report([0, 3, 6, 9, 12, 15, 18, 21]))
values = [0, 3, 6, 9, 12, 15, 18, 21]
