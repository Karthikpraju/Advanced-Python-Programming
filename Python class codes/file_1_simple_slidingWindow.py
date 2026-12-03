l = [2, 4, 7, 11, 15, 20]
t = 22
left = 0
right = len(l) - 1

while left < right:
    current = l[left] + l[right]
    if current == t:
        print("pair found", current)
        break
    elif current < t:
        left += 1
    else:
        right += 1
