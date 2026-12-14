def average(nums: list[int]) -> float | None:
    """Return the Mean of a list of Numbers.

    Args:
        nums: a list of numbers. May be empty.

    Return:
        The mean as float. or 0.0 if empty.
    """

    if not nums:
        return 0
    return sum(nums) / len(nums)


def biggest(nums: list[float]) -> float | None:
    """Return the Biggest number of list.

    Args:
        nums: a list of number. May be empty.

    Return:
        The biggest number. None if empty.
    """

    if not nums:
        return None
    return max(nums)


def is_prime(n: int) -> bool:
    """Return is number prime or not.

    Args:
        n: a number. may be negative.

    Return:
        Is number prime or not.
    """

    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


print(biggest.__doc__)
help(is_prime)
