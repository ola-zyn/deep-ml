import math
def wrongness(forecast, actual):
    res = 0
    for i in range(len(forecast)):
        res += pow(forecast[i] - actual[i], 2)
    
    return math.sqrt(res/len(forecast))
