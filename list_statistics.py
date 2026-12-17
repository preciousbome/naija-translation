# COS 101: three functions that work on a list of numbers


def sum_of_numbers(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

def mean_of_numbers(numbers):
    if len(numbers) == 0:
        return None
    return sum_of_numbers(numbers) / len(numbers)

def median_and_mode(numbers):
    if len(numbers) == 0:
        return None, None

    ordered = sorted(numbers)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        median = ordered[middle]
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2

    highest_count = 0
    mode = numbers[0]
    for number in numbers:
        count = numbers.count(number)
        if count > highest_count:
            highest_count = count
            mode = number

    return median, mode


my_list = [4, 8, 15, 16, 23, 42, 8, 15]
print("Sum:", sum_of_numbers(my_list))
print("Mean:", mean_of_numbers(my_list))
median, mode = median_and_mode(my_list)
print("Median:", median)
print("Mode:", mode)