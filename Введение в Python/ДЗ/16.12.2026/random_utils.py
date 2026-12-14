import random

def random_numbers(a, b):
    return random.randint(a, b)

def random_list(n):
    numbers = []

    for i in range(n):
        a = random.randint(1, 100)
        numbers.append(a)

    return numbers