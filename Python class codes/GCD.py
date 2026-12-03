""" 
So, GCD thing!!

step 1: take in the variables 
        like i,j,size,temp etc....
        
step 2: now temp value will store the value!

step 3: we will send back the value!
"""

def GCD(n):
    i = 0
    temp = 0
    for i in range(n):
        if(n % i == 0):
            temp = i
    
    
    print(temp)


n = int(input("Enter a value: "))

GCD(n)

    