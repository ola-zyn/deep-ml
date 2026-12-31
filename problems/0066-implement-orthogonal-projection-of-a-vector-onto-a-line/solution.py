import numpy as np
def orthogonal_projection(v, L):
    dotVL = 0
    dotLL = 0
    for i in range(len(v)):
        dotVL += v[i] * L[i]
        dotLL += L[i] ** 2
    return np.array(L) * dotVL / dotLL