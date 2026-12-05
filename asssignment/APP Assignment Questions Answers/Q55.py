# Question 55: Create a User-Defined Iterator to Generate a Sequence of Decimal
# Values
# Question
# Write a Python program to create a user-defined iterator NumberIterator that generates a sequence
# of decimal values starting from 0.0 and ending at 1.0 with an increment of 0.25. Implement
# __iter__(), __next__(), and StopIteration.

class NumberIterator:
    def __init__(self, start=0.0, stop=1.0, step=0.25):
        self.current = start
        self.stop = stop
        self.step = step

     def __iter__(self):
         return self

     def __next__(self):
         if self.current > self.stop + 1e-9:
             raise StopIteration
         val = round(self.current, 10)
         self.current += self.step
         return val

for num in NumberIterator(0.0, 1.0, 0.25):
    print(num)
