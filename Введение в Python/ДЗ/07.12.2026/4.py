def maximum(a, b, c, d):
    result = a

    if b > result:
        result = b
    elif c > result:
        result = c
    elif d > result:
        result = d

    return result