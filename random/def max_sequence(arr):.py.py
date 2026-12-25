def max_sequence(arr):
    max1 = 0
    current = 0
    for i in arr:
        current += i
        if current<0:current = 0
        if current > max1:max1 = current
    return max1
max_sequence([-2, 1, -3, 4, -1, 2, 1, -5, 4])