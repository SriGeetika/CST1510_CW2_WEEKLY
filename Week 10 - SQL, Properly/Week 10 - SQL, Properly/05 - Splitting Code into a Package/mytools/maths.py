def average(numbers):
    if numbers:
        return sum(numbers) / len(numbers)
    else:
        return "The list of numbers is empty... Cannot compute average"