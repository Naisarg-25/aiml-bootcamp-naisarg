# if/elif implementation


def fizzbuzz_bazz(n):
    if n % 105 == 0:
        return "FizzBuzzBazz"

    elif n % 15 == 0:
        return "FizzBuzz"

    elif n % 21 == 0:
        return "FizzBazz"

    elif n % 35 == 0:
        return "BuzzBazz"

    elif n % 3 == 0:
        return "Fizz"

    elif n % 5 == 0:
        return "Buzz"

    elif n % 7 == 0:
        return "Bazz"

    else:
        return str(n)


for i in range(1, 101):
    print(fizzbuzz_bazz(i))

# Compact comprehension implementation

result = [
    "".join(
        word
        for divisor, word in [(3, "Fizz"), (5, "Buzz"), (7, "Bazz")]
        if i % divisor == 0
    )
    or str(i)
    for i in range(1, 101)
]

print(result)
