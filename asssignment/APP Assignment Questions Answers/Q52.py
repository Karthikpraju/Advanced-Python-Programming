# Question 52: CSV Data Cleaning and JSON File Conversion Using Python
# Question
# You are given a CSV dataset containing employee information, including their names, ages, salaries, and
# joining dates. However, the dataset contains missing values, extra whitespace, and invalid entries. Write
# a Python program using the built-in csv and json modules to clean the dataset, validate the records,
# and convert the cleaned data into a structured JSON file (cleaned_data.json with 2-space
# indentation).

import csv
import json

raw_data = """Name,Age,Salary,Join Date
Alice, 30, 95000, 2015-03-01
Bob, , 60000, 2018-07-15
Charlie, 35, Unknown, 2024-02-01
Diana, 40, 110000, 2021-11-03"""

lines = raw_data.strip().splitlines()
reader = csv.DictReader(lines)
cleaned_records = []

for row in reader:
    name = row["Name"].strip()
    age_str = row["Age"].strip()
    salary_str = row["Salary"].strip()
    join_date = row["Join Date"].strip()

     if not age_str or not salary_str or salary_str == "Unknown":
         continue

     try:
            age = int(age_str)
            salary = float(salary_str)
            cleaned_records.append({






                "name": name,
                "age": age,
                "salary": salary,
                "join_date": join_date
         })
     except ValueError:
         continue

with open("cleaned_data.json", "w") as jf:
    json.dump(cleaned_records, jf, indent=2)

print("Cleaned data written to cleaned_data.json")
