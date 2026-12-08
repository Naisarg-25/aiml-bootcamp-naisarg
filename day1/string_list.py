
# TASK 05 - String and List Manipulation

# 1. Reverse sentence word-by-word
def reverse_words(sentence):
    words = sentence.split()
    return " ".join(words[::-1])


# 2. Count word occurrences
def word_count(sentence):
    words = sentence.lower().split()
    count = {}

    for word in words:
        if word in count:
            count[word] += 1
        else:
            count[word] = 1

    return count


# 3. Filter even numbers and double them
def even_double(nums):
    return [x * 2 for x in nums if x % 2 == 0]


# 4. Remove duplicates and sort
def unique_sorted(items):
    return sorted(set(items))


# 5. Check palindrome
def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


# Testing all functions
print("1. Reverse words:")
print(reverse_words("the cat sat"))

print("\n2. Word count:")
print(word_count("python is easy and python is powerful"))

print("\n3. Even numbers doubled:")
print(even_double([1, 2, 3, 4, 5, 6, 7, 8]))

print("\n4. Unique sorted items:")
print(unique_sorted([5, 2, 8, 2, 1, 5, 9, 1]))

print("\n5. Palindrome:")
print(is_palindrome("madam"))
print(is_palindrome("hello"))
