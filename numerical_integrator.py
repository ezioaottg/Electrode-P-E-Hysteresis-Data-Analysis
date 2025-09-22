import numpy as np
import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from typing import Iterable


def integrate(x: np.ndarray,
              y: np.ndarray) -> float:
    """ 
    Wrapper for np.trapz which uses the trapezoidal rule to integrate a discrete dataset.
    Not useful, just used so I can logically tell when I'm integrating lol
    """
    
    return np.trapz(y,x)


def turning_points(data_set: np.ndarray | list) -> list[dict]:
    """
    Finds the indices of the turning points for a continuous disrete set of datapoints.
    This function does handle plateateaus of repeating numbers, i.e. [0,1,2,3,4,5,5,5,3,2,1].

    Returns a list of dictionaries. Each dictionary contains the data for a turning point.
    """


    # Data set can't have a turning point if it has less than 3 points
    n = len(data_set)
    if n < 3:
        return []

    # creates a list of zeroes (n-1) in length
    diffs = [0]*(n-1)
    for i in range(n-1):

        # Recall that booleans are also represented as 1 or 0 in Python
        # This will append change the ith value in the list if the next point in a data set is a step-up, flat, or step-down respectively
        diffs[i] = (data_set[i+1] > data_set[i]) - (data_set[i+1] < data_set[i])

    # Handles data plateaus by propagating to the next nearest non-zero.
    # Specifically this fills in zeroes with the direction coming from the left
    for i in range(1,n-1):
        if diffs[i] == 0:
            diffs[i] = diffs[i-1]
    # Previous part however can't fill in data sets that lead with plateaus
    # This fills in zeroes coming from the back
    for i in range(n-3, -1, -1):
        if diffs[i] == 0:
            diffs[i] = diffs[i+1]
    
    # Now the turning points are where the sign changes
    # This also handles plateaus by moving right or moving left until the value changes, giving us a beginning or end to a plateau that turns
    tps = []
    index = 1

    for i in range(1, n-1):
        right_dir = diffs[i]
        left_dir = diffs[i-1]

        # If it decreases then increases, it is a local minimum
        if left_dir < 0 and right_dir < 0:
            value = data_set[i]

            #This part handles plateaus by finding the left & right value of the plateau
            left_index = i
            right_index = i
            while left_index - 1 >= 0 and data_set[left_index - 1] == value:
                left_index -= 1
            while right_index + 1 <= n and data_set[right_index + 1] == value:
                right_index += 1
            tps.append({'type': 'max', 'start': left_index, 'end': right_index, 'value': value})

        # If it increases then decreases, it is a local minimum, it is very similar to before
        if left_dir > 0 and right_dir < 0:
            value = data_set[i]

            left_index = i
            right_index = i
            while left_index - 1 >= 0 and data_set[left_index - 1] == value:
                left_index -=1

            while right_index + 1 <= n and data_set[right_index + 1] == value:
                right_index += 1
            tps.append({'type': 'max', 'start': left_index, 'end': right_index, 'value': value})



    return tps





        
    

        
            



