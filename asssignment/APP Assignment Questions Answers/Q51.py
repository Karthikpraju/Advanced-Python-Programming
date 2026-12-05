# Question 51: File and Directory Management Using Python's os and time
# Modules
# Question
# You are developing a Python Assignment Management System to organize student assignments. Write a
# Python program using the built-in os and time modules to create directories, manage files, and
# retrieve file and directory information. Your program should perform the following operations:
#   1. Create Directories: Create a nested directory structure named
#      My_Project/assignments/task1 using os.makedirs(). Ensure that the program does
#      not generate an error if the directories already exist.
#   2. Display Directory Information: Display the current working directory using os.getcwd() and its
#      byte-string representation using os.getcwdb().
#   3. Create and Write a File: Create a Python file named sample.py inside the task1 directory and
#      write the statement print('Python Assignment') into it.
#   4. Check Directory: Verify whether the specified directory exists using os.path.isdir().
#   5. Calculate Total File Size: Use os.walk() to traverse the directory structure and calculate the
#      total size of all files using os.path.getsize().
#   6. Retrieve File Timestamps: Retrieve the file's access time and last modification time using
#      os.path.getatime() and os.path.getmtime(). Convert these timestamps into a readable
#      format using time.ctime().
#   7. List Directory Contents: Display all files and directories present in the specified directory using
#      os.listdir().

import os
import time

# 1. Create nested directories safely
dir_path = os.path.join("My_Project", "assignments", "task1")
os.makedirs(dir_path, exist_ok=True)

# 2. Display current working directory and byte-string format
print("Current Working Directory:", os.getcwd())
print("Byte String Format:", os.getcwdb())

# 3. Create and write sample.py inside task1
file_path = os.path.join(dir_path, "sample.py")
with open(file_path, "w") as f:
    f.write("print('Python Assignment')")

# 4. Check if directory exists
print(os.path.isdir(dir_path))

# 5. Calculate total file size using os.walk()
total_size = 0
for root, dirs, files in os.walk("My_Project"):
    for file in files:





        total_size += os.path.getsize(os.path.join(root, file))
print(f"total_size: {total_size} bytes")

# 6. Retrieve file timestamps
atime = time.ctime(os.path.getatime(file_path))
mtime = time.ctime(os.path.getmtime(file_path))
print("access time:", atime)
print("Last modified time:", mtime)

# 7. List directory contents
print("list of files in the directory:", os.listdir(dir_path))
