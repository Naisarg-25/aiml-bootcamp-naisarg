it = iter(
    [
        1,
        2,
        3,
    ]
)

while True:
    try:
        print(next(it))
        pass
    except StopIteration:
        break
