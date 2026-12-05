# Question 26: Sum of unique elements
# Question
# Given an array of integers, find the sum of unique elements in the array. An element is considered
# unique if it appears only once in the array. In addition to the sum, also print the elements that
# contributed to the sum.
# Example 1: [1, 3, 2, 3, 2, 4] → Unique Elements: 1 4, Sum: 5
# Example 2: [10, 20, 10, 30, 40, 30] → Unique Elements: 20 40, Sum: 60
# Example 3: [5, 5, 5, 5] → Unique Elements: None, Sum: 0

from collections import Counter

def sum_unique_elements(arr):
    freq = Counter(arr)
    unique = [x for x in arr if freq[x] == 1]
    print("Unique Elements:", " ".join(map(str, unique)) if unique else
"None")
    print("Sum:", sum(unique))

sum_unique_elements([1, 3, 2, 3, 2, 4])
