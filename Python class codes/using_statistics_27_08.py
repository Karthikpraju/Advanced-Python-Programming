import statistics

marks = list(map(int, input("Enter the marks: ").split()))

print("\n------ statistics analysis ------")
print("Marks: ", marks)
print("Mean: ", statistics.mean(marks))
print("Median: ", statistics.median(marks))
print("Mode: ", statistics.mode(marks))
print("Standard Deviation: ", statistics.stdev(marks))