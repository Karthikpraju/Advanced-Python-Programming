def fibo(position, memory):
    if position in memory:
        return memory[position]
    if position <= 2:
        return 1
    memory[position] = fibo(position - 1, memory) + fibo(position - 2, memory)
    
    return memory[position]
    
position = 9
memory = {}

print(fibo(position, memory))
