import numpy as np

arr1 = np.array([int(x) for x in input("Enter numbers with space in between(for first array): ").split()])
arr2 = np.array([int(x) for x in input("Enter numbers with space in between(for second array): ").split()])

p1 = np.size(arr1) - 1
p2 = np.size(arr2) - 1

new_arr = np.zeros((np.size(arr1) + np.size(arr2)), dtype = int)
new_arr[:np.size(arr1)] = arr1.copy()
p = np.size(new_arr) - 1

print(new_arr)

while p2 >= 0:
    if arr1[p1] > arr2[p2]:
        new_arr[p] = arr1[p1]
        p1 -= 1
    else:
        new_arr[p] = arr2[p2]
        p2 -= 1
    p -= 1

print(new_arr)
