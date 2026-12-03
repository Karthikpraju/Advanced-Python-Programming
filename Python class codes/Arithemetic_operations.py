# Take choice form the Users and print that Airthmetic Operation

while True:
    print("1. Add\n2. Subtract\n3. Multiply\n4. Modulus\n5. Divide\n")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        a = int(input("a: "))
        b = int(input("b: "))
        print(f"{a} + {b} : {a+b}")
    elif choice == 2:
            a = int(input("a: "))
            b = int(input("b: "))
            print(f"{a} - {b} : {a-b}")
    elif choice == 3:
                a = int(input("a: "))
                b = int(input("b: "))
                print(f"{a} * {b} : {a*b}")
    elif choice == 4:
                a = int(input("a: "))
                b = int(input("b: "))
                print(f"{a} % {b} : {a%b}")
    elif choice == 5:
                a = int(input("a: "))
                b = int(input("b: "))
                if b == 0:
                    print("cannot be divided by zero!")
                    continue
                else:
                    print(f"{a} / {b} : {a/b}")
    
print("Enter a correct choice! (or) thank you for playing")
    
# Match case statement acts as swich condition in python!!              
                
while True:
    print("1. Add\n2. Subtract\n3. Multiply\n4. Modulus\n5. Divide\n")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            a = int(input("a: "))
            b = int(input("b: "))
            print(f"{a} + {b} : {a+b}")
        case 2:
            a = int(input("a: "))
            b = int(input("b: "))
            print(f"{a} - {b} : {a-b}")
        case 3:
            a = int(input("a: "))
            b = int(input("b: "))
            print(f"{a} * {b} : {a*b}")    
        case 0 | 99: # we can have multiple cases like what we have here! 
            print("Program Terminated!")
            break
        case _: # this is a Default case
            print("Invalid Choice!")         