
def calculate_stats(numbers: list) -> dict:
    """
    Calculate minimum, maximum, mean, and count
    for a list of numbers.
    """

    if not numbers:
        return {"error": "empty list"}

    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "count": len(numbers)
    }


# Testing
print(calculate_stats([10, 20, 30, 40, 50]))
print(calculate_stats([]))



def safe_divide(a: int, b: int) ->int:
    """
    Divide a by b safely.
    Return None if division by zero occurs.
    """

    try:
        return a / b

    except ZeroDivisionError:
        return "number not divided by zero"


# Testing
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(100, 5))
