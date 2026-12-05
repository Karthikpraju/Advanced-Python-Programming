# Question 46: Filter Characters from a String
# Question
# You are given two strings: a target string and a reference string. Remove all characters from the
# target string that are present in the reference string and return the resulting string.
# Constraints: 1 ≤ target.length ≤ 10⁵ , 1 ≤ reference.length ≤ 10⁵
# Example 1: target = "programming", reference = "grm" → "poain"
# Example 2: target = "hello world", reference = "lo" → "he wrd"
# Example 3: target = "abcdef", reference = "xyz" → "abcdef"

def filter_characters(target, reference):
    remove_set = set(reference)
    return "".join(ch for ch in target if ch not in remove_set)

print(filter_characters("programming", "grm")) # poain
print(filter_characters("hello world", "lo")) # he wrd
