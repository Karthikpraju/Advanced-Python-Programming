vowel = 'aeiouAEIOU' # I think it is better to take the string itself
                    # or as a set!

# word = input("Enter a String: ")
word = "Hello World"

w = list(word)

l = 0
r = len(w) - 1

while (l < r):
    if w[l] in vowel:
        l += 1
    elif w[r] in vowel:
        r -= 1
    else:
        w[l] , w[r] = w[r], w[l]
        
    l += 1
    r -= 1
    
    
word = ''.join(w)

print(word)
        