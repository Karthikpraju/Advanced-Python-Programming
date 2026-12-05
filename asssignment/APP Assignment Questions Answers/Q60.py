# Question 60: Industrial Sensor Readings – NumPy Array Insertion
# Question
# A smart industrial monitoring system stores numerical sensor readings, such as temperature values, in a
# NumPy array: [10, 20, 30, 40, 50]. An operator needs to insert a new sensor reading at a
# specific position in the array. Since the system is designed to store only numerical integer values, the
# operator must not enter characters or text such as A, Hello, or 25.5. The system should validate the
# entered element using the isdigit() method, handle invalid numerical input using ValueError and
# invalid insertion positions using IndexError, and display a completion message using the finally
# block.

import numpy as np

def insert_sensor_reading():
    readings = np.array([10, 20, 30, 40, 50])
    print("Original Array:", readings)

      try:
             pos = int(input(f"Enter insertion position (0 to {len(readings)}):
"))
             if pos < 0 or pos > len(readings):
                 raise IndexError("Insertion position out of range.")

        elem = input("Enter new integer sensor reading: ").strip()
        if not elem.isdigit():
            raise ValueError("Invalid input. Only positive integer digits
are allowed.")

             readings = np.insert(readings, pos, int(elem))
             print("Updated Array:", readings)






     except ValueError as ve:
         print("ValueError:", ve)
     except IndexError as ie:
         print("IndexError:", ie)
     finally:
         print("Sensor reading insertion completed.")

insert_sensor_reading()
