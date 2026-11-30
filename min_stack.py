from collections import deque

def Min_Stack(n, stk):
    if not stk or stk[-1] >= n:
        stk.append(n)
    else:
        min = stk[-1]
        stk.append(min)

def pop_element(stk):
    stk.pop()

def push(stk, num):
    stk.append(num)

def top(stk):
    return stk[-1]

def get_input():
    num = int(input("Enter an integer: "))
    return num

main_stack = deque()
min_stack = deque()
n1 = get_input()
main_stack.append(n1)
Min_Stack(n1, min_stack)
n2 = get_input()
main_stack.append(n2)
Min_Stack(n2, min_stack)
n2 = get_input()
main_stack.append(n2)
Min_Stack(n2, min_stack)
n2 = get_input()
main_stack.append(n2)
Min_Stack(n2, min_stack)
main_stack.pop()

print(min_stack)
print(main_stack)

