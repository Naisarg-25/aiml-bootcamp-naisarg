def fib_list(n):
    a, b = 0, 1
    fib_sequence = []
    for _ in range(n):
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence


print(fib_list(10))


def fib_gen(n):
    a, b = 0, 1
    for _ in range(n):
        print("about to yield", a)
        yield a
        a, b = b, a + b


list(fib_gen(10))
