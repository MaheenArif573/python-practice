import numpy as np

numbers = [int(x) for x in input("Enter integers with space in between: ").split()]
k = int(input("Enter value for k: "))
k_list = np.zeros((k), dtype = int)
dict = {}

for num in numbers:
    if num not in dict:
        dict[num] = 1
    else:
        dict[num] += 1

print(dict)
temp = 0
if k > len(dict):
    print("invalid value of k.")
else:
    for key, value in dict.items():
        if value >= temp:
            min = np.argmin(k_list)
            k_list[min] = key
            temp = value
        else:
            continue

print(k_list)