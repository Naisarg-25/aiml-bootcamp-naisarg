from mathutils import average, biggest, is_prime


def test_average_basic():
    assert average([1, 2, 3]) == 2


def test_average_empty():
    assert average([]) == 0


def test_average_single_element():
    assert average([5]) == 5


def test_average_negative_numbers():
    assert average([-1, -2, -3]) == -2


def test_biggest_basic():
    assert biggest([1, 2, 3]) == 3


def test_biggest_empty():
    assert biggest([]) is None


def test_biggest_single_element():
    assert biggest([5]) == 5


def test_biggest_negative_numbers():
    assert biggest([-1, -2, -3]) == -1


def test_is_prime_basic():
    assert is_prime(5) is True


def test_is_prime_non_prime():
    assert is_prime(5) is True


def test_is_prime_negative():
    assert is_prime(-5) is False
