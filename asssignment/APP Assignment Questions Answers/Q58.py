# Question 58: Automated Course Project Team Allocation
# Question
# Imagine that your MCA department is organizing a semester-end industry-oriented project. There are 12
# students from different departments (CSE, Data Science, AI, Cyber Security). The coordinator enters the
# required team size from the command line (python allocation.py 3). The program performs:
#   1. Group students by department (defaultdict)
#   2. Generate possible teams (itertools.combinations())
#   3. Randomly select a team (random.sample())
#   4. Calculate the team's total marks (functools.reduce())
#   5. Calculate average marks (math)
#   6. Record the allocation date (datetime)
#   7. Accept team size from the command line (sys.argv)

import sys
import math
import random
import datetime
import itertools
from collections import defaultdict
from functools import reduce

def main():
    team_size = int(sys.argv[1]) if len(sys.argv) > 1 else 3

    # 12 students across 4 departments
    raw_students = [
        ("CSE", "Anita", 85), ("CSE", "Rahul", 78), ("CSE", "Priya", 92),
("CSE", "Kiran", 80),
        ("Data Science", "Sneha", 88), ("Data Science", "Vikram", 76),
("Data Science", "Meera", 91),
        ("AI", "Arjun", 84), ("AI", "Divya", 89), ("AI", "Rohan", 77),
        ("Cyber Security", "Neha", 82), ("Cyber Security", "Siddharth", 86)
    ]

     # 1. Group students by department
     dept_groups = defaultdict(list)
     for dept, name, marks in raw_students:
         dept_groups[dept].append((name, marks))

     dept = "CSE"
     members = dept_groups[dept]

     # 2. Generate possible teams
     possible_teams = list(itertools.combinations(members, team_size))
     if not possible_teams:
         print("Not enough students in department for team size", team_size)
         return

     # 3. Randomly select a team
     selected_team = random.sample(possible_teams, 1)[0]

     # 4. Calculate total marks using reduce()
     total_marks = reduce(lambda acc, s: acc + s[1], selected_team, 0)

    # 5. Calculate average marks using math
    avg_marks = math.fsum([s[1] for s in selected_team]) /
len(selected_team)

     # 6. Record allocation date
     alloc_date = datetime.date.today().strftime("%d-%m-%Y")

     print("===== PROJECT TEAM ALLOCATION =====")
     print(f"Team Size: {team_size}")
     print(f"Allocation Date: {alloc_date}")
     print(f"Department: {dept}")






     print("Selected Team:")
     for idx, (name, marks) in enumerate(selected_team, start=1):
         print(f"{idx}. {name} - {marks}")
     print(f"Total Marks: {total_marks}")
     print(f"Average Marks: {avg_marks:.2f}")

if __name__ == "__main__":
    main()
