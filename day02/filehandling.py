with open("big.txt", "w") as f:
    for i in range(500000):
        f.write(f"This is line {i}\n")

with open("big.txt", "r") as f:
    count = 0
    for line in f:
        count += 1
    print(f"Total lines: {count}")

count_lines = 0
word = "1000"
with open("big.txt", "r") as f:
    for line in f:
        if word in line:
            count_lines += 1
print(f"Total {word}s counted: {count_lines}")


def read_python_lines(filename):
    with open(filename, "r") as f:
        for line in f:
            if word in line:
                yield line


def filter_lines(lines):
    for line in lines:
        if "def" in line:
            yield line


python_lines = read_python_lines("big.txt")
filtered_lines = filter_lines(python_lines)

for line in filtered_lines:
    print(line)
