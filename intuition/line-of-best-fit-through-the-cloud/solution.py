def best_slope(xs, ys):
    sumXY = 0
    sumX2 = 0

    for i in range(len(xs)):
        sumXY += xs[i] * ys[i]
        sumX2 += xs[i] * xs[i]
    
    return sumXY / sumX2
