# Question 54: Generator Function to Extract Vowels from a Given Name
# Question
# Write a Python program to create a generator function getvowels(name) that accepts a person's
# name as input and returns only the vowels present in the name using the yield statement.
# Input: Priyanka → Output: i, a, a

def getvowels(name):
    vowels = "aeiouAEIOU"
    for ch in name:
        if ch in vowels:
            yield ch

name = input("Enter name: ")
for v in getvowels(name):
    print(v)
