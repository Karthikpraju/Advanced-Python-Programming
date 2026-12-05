# Question 56: Move All Zeros to the End of a List While Maintaining the Order of
# Non-Zero Elements
# Question
# You are given a list of integers containing both zeros and non-zero elements. Move all zeros to the end
# of the list while maintaining the original relative order of the non-zero elements using list
# comprehension.
# Constraints: 1 ≤ len(l) ≤ 100
# Example 1: [0, 1, 0, 2, 0, 3] → [1, 2, 3, 0, 0, 0]
# Example 2: [4, 0, 5, 0, 2, 0, 8] → [4, 5, 2, 8, 0, 0, 0]

def move_zeros_to_end(l):
    non_zeros = [x for x in l if x != 0]
    zeros = [x for x in l if x == 0]
    return non_zeros + zeros

print(move_zeros_to_end([0, 1, 0, 2, 0, 3]))    # [1, 2, 3, 0, 0, 0]
print(move_zeros_to_end([4, 0, 5, 0, 2, 0, 8])) # [4, 5, 2, 8, 0, 0, 0]
