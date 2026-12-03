import random

questions = [
    
    "What is python module?",
    "What is python package?",
    "What is recursion?",
    "What is lambda functions?",
    "What is dictonary?",
    "What is polymorphism?",
    "What is exception handling?",
    "What is file Handling?",
    "What is Constructor?"
]

question = random.choice(questions)

print("------ Python Quiz ------")
print("Question: ")
print(question)

answer = input("\n Enter the answer")
print("\n your answer: ", answer)
print("\nanswer recorded sucessfully!!!!!!")