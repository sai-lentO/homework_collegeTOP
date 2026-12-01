def proizvedenie(a, b):
    if a > b:
        a, b = b, a

    result = 1

    for i in range(a, b + 1):
        result = result * i

    return result