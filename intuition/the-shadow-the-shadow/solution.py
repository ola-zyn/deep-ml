import math
def shadow(arrow, direction):
    a, b = arrow
    c, d = direction

    return (a * c + b * d) / math.hypot(c, d)
