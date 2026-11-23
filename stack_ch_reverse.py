word = "PYTHON"
stack = []
reversed_stack = []

for ch in word:
    stack.append(ch)
print("".join(stack))
   


while len(stack) > 0:
    x =  stack.pop()
    reversed_stack.append(x)
print("".join(reversed_stack))

    