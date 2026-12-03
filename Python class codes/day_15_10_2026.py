# class Student:
#     name = "Sudhi"
#     def display():
#         pass
    
# student = Student()
# field = input("Enter attribute name: ")
# value = input("Enter attribute value: ")
# setattr(student, field, value)
# print("Updated Value: ", getattr(student, field))
# print("Student has attribute {field}:", hasattr(student, field))

# for i in dir(Student): #filter only attributes and methods defined
#     if not i.startswith("__"):
#         print("", i)
        
# # delete attribute from the same object
# if hasattr(student, field):
#     delattr(student, field)
#     print(f"Attribute '{field}' deleted sucessfully")
    
# print(f"Student has attribute {field}: ", hasattr(student, field))
# print(dir(student)) 
# print(callable(Student))
# print(callable(Student.display))
# print(callable(Student.name))

# # Output: 
# Enter attribute name: Marks
# Enter attribute value: 99
# Updated Value:  99
# Student has attribute {field}: True
#  display
#  name
# Attribute 'Marks' deleted sucessfully
# Student has attribute Marks:  False
# ['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__firstlineno__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__static_attributes__', '__str__', '__subclasshook__', '__weakref__', 'display', 'name']
# True
# True
# False

# # ID example
# a = [10, 20, 30]
# b = a
# c = [10, 20, 30]

# print("ID of a: ", id(a))
# print("ID of b: ", id(b))
# print("ID of c: ", id(c))

# print("a and b are the same object: ", a is b)
# print("a and c are the same object: ", a is c)
# print("a and c have same Identity: ", id(a) == id(c))
# print("a and c have same conctents: ", a == c)

# do not use id() to compare the content of the objects 
# use == for the value equality and is for object identity


# issubclass example

# class Pets: pass
# class Dog(Pets): pass

# d1 = Dog()
# print(issubclass(Dog, Pets))
# print(isinstance(Dog, Pets))
# print(isinstance(Pets, Dog))
# print(isinstance(d1, Dog))

# x = True
# print(isinstance(x, int))

# # using help() Introspection
# import math
# help(math.sqrt)
# help(math.trunc)

# global_var = "global scope vaiable"

# def test_scopes():
#     local_var = "local scope variable"
#     print("Local: ", "local_var" in locals())
#     print("Global: ", "global_var" in globals())
    
# test_scopes()

# Output:
#     Local:  True
#     Global:  True

# search_id = input("Enter record_ID: ").strip()
# found = False

# with open("large.txt", "r", encoding = "utf-8") as file:
#     for line in file:
#         line = line.strip()
        
#         # extract the record ID
        
#         record_id = line.split(":")[0].split()[1]
#         if record_id == search_id:
#             print("Record found:", record_id)
#             found = True
#             break

# if not found:
#     print("record not found")
#     '''
#     splt = line.split(":")
#     splt1 = line.split(":")[0]
#     splt2 = line.split(":")[0].split()[1]
#     print("split line:", splt)
#     '''

# # encoding and decoding
# text = "ನಿಮಗೆ ಯಾವ ಆಟ ಇಷ್ಟ Which sport do you like"
# encoded_text = text.encode("utf-8") # converts a string into bytes

# print(encoded_text)
# print(encoded_text.decode("utf-8")) # converts bytes into a string

# with open("output.txt", "w", encoding = "utf-8", buffering = 4096) as file:
#     for i in range(1001):
#         file.write(f"Student record {i + 1}\n")
        
# print("Records written successfully!")

# Flushing the buffer
# with open("status.txt", "w", encoding = "utf-8") as file:
#     file.write("Processing started\n")
#     file.flush()
#     file.write("Flushing completed!")

# write to and read a binary file
# data = bytes([65, 66, 67, 68, 69])
# with open("student.bin", "wb") as file:
#     file.write(data)
# print("Binary data written successfully")

# with open("student.bin", "rb") as file:
#     data = file.read()
# print(data)
# print("Number of Bytes: ", len(data))

# # understanding bytes and bytearray
# data = bytes([65, 66, 67]) # bytes cannot be modified after creation
# print("Bytes: ", data)
# # data[0] = 90
# # print("Modified bytes: ", data)

# mutable_array = bytearray([65, 66, 67])
# mutable_array[0] = 90
# print("Modified bytearray: ", mutable_array)
# print("As text: ", mutable_array.decode("ascii"))

# from io import BytesIO

# stream = BytesIO()
# stream.write(b"Hello MCA") # Writes bytes to the stream
# print("Position after writting: ", stream.tell()) # returns the current 
# stream.seek(0) # move the position to the beginning
# data = stream.read() # Reads bytes from the urrent position
# print("Data: ", data)
# print("getvalue(): ", stream.getvalue())
# print("As text: ", data.decode("utf-8"))

# FILENAME = "student_records.pkl"
# def load_records():
#     if os.path.exists(FILENAME):
#         with open(FILENAME, "rb") as file:
#             return pickle.load(file)
#         return
# def save_records(records):
#     with open(FILENAME, "wb") as file:
#         pickle.dump(records, file)
            
# def add_student(records):
#     roll_no = input("Enter roll number: ").strip()
#     if any(s["roll_no"] == roll_no for s in records):
#         print("Roll number already exists")
#         return 
#     name = input("roll number already exists!")
#     records.append({"roll_no": roll_no, "name": name, "marks": marks})
#     save_records(records)
#     print("Student record saved")
    
# def display_students(records):
#     if not records:
#         print("No records available")
#         return 
#     for student in records:
#         print(student)

# def search_student(records):
#     roll_no = input("Enter roll number to search: ").strip()
#     for student in records:
#         if student["roll_no"] == roll_no:
#             print("record found: ", student)
#             return
#         print("student not found")
        
# while True:
#     print("\n1. add student")
#     print("\n2. display students")
#     print("\n3. search student")
#     print("\n4. exit")
    
#     if choice == 1:
#         add_student(records)
#     elif choice == 2:
#         display_students(records)
#     elif choice == 3:
#         search_student(records)
#     elif choice == 4:
#         print("Exit program")
#         exit
#     else:
#         print("invalid choice!")