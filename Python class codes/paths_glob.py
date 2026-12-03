'''
import shutil

shutil.copy("Output.txt","student.txt")
shutil.copy2("Output.txt","student.txt")
print("files copied successfully")
'''
'''
import shutil

shutil.move("large.txt","MCA_Records_backup")
print("file moved successfully")
'''
'''
import shutil

total,used,free=shutil.disk_usage(".")
print("Total spaces:",round(total/(1024 ** 3),2),"GB")
print("used spaces:",round(used/(1024 ** 3),2),"GB")
print("free spaces:",round(free/(1024 ** 3),2),"GB")

'''
'''
import os
import shutil

folder="amritha"
if os.path.exists(folder):
    shutil.rmtree(folder)
    print("Removes directory tree recursively ")
else:
    print(f"the folder {folder} does not exists.")
    
'''
'''
import glob

for file in glob.glob("College/**/*.txt"):
    print(file)
'''
''' 
import glob

for file in glob.glob("College/**/*.txt",recursive=True):
    print(file)
'''
'''
from pathlib import Path

for file in Path("College").rglob("*.txt"):
    print(file)
'''
'''
import os

for root,dirs,files in os.walk("College"):
    print("\Directory:",root)
    for directory in dirs:
        print("Subdirectory:",directory)
    for file in files:
        print("file",file)
'''
'''
import os

for root,dirs,files in os.walk("College"):
    for file in files:
        if file.endswith(".txt"):
            print(os.path.join(root,file))
'''
'''
#calculate total size of files
import os

total_size=0
for root,dirs,files in os.walk("College"):
    for file in files:
        path=os.path.join(root,file)
        try:
            total_size += os.path.getsize(path)
        except OSError:
            print("could not access path",path)
print("Total size:",total_size,"bytes")         

'''
'''
#writinh JSON dumps() and loads()

import json

student_1={"name":"rahul","marks":90,"passed":True}
json_text=json.dumps(student_1)
print("Json date:",json_text)

restored_student=json.loads(json_text)
print("Student name:",restored_student["name"])
print("Marks:",restored_student["marks"])

'''
'''
import json

student_2={"roll_no": 102,"name":"Ravi","marks":[85,80,90]}

with open("student_2.json","w",encoding="utf-8") as file:
    json.dump(student_2,file,indent=4)
    print("data saved")

with open("Student_2.json","r",encoding="utf-8") as file:
    data=json.load(file)
print("student:",data["name"])
print("Total matks:",sum(data["marks"]))
'''

'''
import json

text='{"name":"Anu","marks":90}'
try:
    data=json.loads(text)
    print(data)
except json.JSONDecodeError as error:
    print("Invalid JSON:",error)
'''
'''
import json

filename="student_report.json"
with open(filename,"r",encoding="utf-8") as file:
    students=json.load(file)
for student in students:
    python_marks=float(student["python_marks"])
    DBMS_Marks=float(student["DBMS_Marks"])
    student["Total:"]=python_marks+DBMS_Marks
    student["average"]=student["total"]/2
    
with open(filename,"w",encoding="utf-8") as file:
    json.dump(students,file,indent=4)
print("Exsisting json file updated successfully")
'''
'''
#student records
import csv
students=[
    ["RollNo","Name","python_marks","dbms_marks"],
    [101,"anu",90,85],
    [102,"ravi",85,78],
    [103,"Merra",95,97]
]
with open("results.csv","w",newline="",encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)
print("CSV file created:")
with open("results.csv","r",newline="",encoding="utf-8") as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)
import csv
with open("results.csv","r",newline="",encoding="utf-8") as file:
    reader=csv.DictReader(file)
    students=list(reader)
    fields=reader.fieldnames.copy()
for column in ["Total","Average"]:
     if column not in fields:
         fields.append(column)
for student in students:
    python_marks = float(student["python_marks"])
    dbms_marks = float(student["dbms_marks"])
    total=python_marks+dbms_marks
    average=total/2
    student["Total"]=total
    student["Average"]=average
    
with open("results.csv","w",newline="",encoding="utf-8") as file:
    writer=csv.DictWriter(file,fieldnames=fields)
    writer.writeheader()
    writer.writerows(students)
print("Existing CSV file updated successfully")
'''
import csv
import json
students=[
    ("RollNo":101,"name":"raju","Python_marks":90,"Dbms_marks":80),
    ("RollNo":102,"name":"ramesh","Python_marks":96,"Dbms_marks":88),
    ("RollNo":103,"name":"anu","Python_marks":93,"Dbms_marks":82),
    ("RollNo":104,"name":"anitha","Python_marks":91,"Dbms_marks":87),
]
