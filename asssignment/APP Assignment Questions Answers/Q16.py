# Question 16: Separate Letters and Numbers from a String
# Question
# You are given a string consisting of lowercase alphabets and digits. Your task is to:
#   1. Extract all letters from the string (in the same order of appearance)
#   2. Extract all digits from the string (in the same order of appearance)
# Return the result as a list containing: [letters, digits].
# Constraints: 1 ≤ length of string ≤ 10⁵ , string contains only lowercase English letters and
# digits (0–9).
# Example 1: s = "a1b2c3d4" → ["abcd", "1234"]
# Example 2: s = "x9y8z7" → ["xyz", "987"]
# Example 3: s = "12345" → ["", "12345"]
# Example 4: s = "abcdef" → ["abcdef", ""]

def separate_letters_digits(s):
    letters = [ch for ch in s if ch.isalpha()]
    digits = [ch for ch in s if ch.isdigit()]
    return ["".join(letters), "".join(digits)]

print(separate_letters_digits("a1b2c3d4")) # ['abcd', '1234']
print(separate_letters_digits("12345"))    # ['', '12345']
