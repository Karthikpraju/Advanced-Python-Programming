# students things

marks = list(input("Enter the marks of students separated by space: ").split())
marks_duplicate = []
others = []

print("\n\nlist before processing: ")
for i in marks:
    print(i, end=" ")

print(" ")
for mark in marks:
    try:
        # Converting to float triggers ValueError if mark isn't numeric
        valid_mark = float(mark)
        marks_duplicate.append(mark)
    except ValueError as val:
        print("\nMarks should be numeric only. Something else found in list, please check the list. Error: ", val)
        others.append(mark)
    except Exception as e:
        print("\nAn unexpected error occurred: ", e)
        others.append(mark)

print("\n\nlist after processing: ")
for i in marks_duplicate:
    print(i, end=" ")

print("\n\nlist of other values found inside the list: ")
for i in others:
    print(i, end=" ")