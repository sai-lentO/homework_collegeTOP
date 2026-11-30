def min_index(numbers):
    minimum = 0

    for i in range(len(numbers)):
        if numbers[i] < numbers[minimum]:
            minimum = i

    return minimum
