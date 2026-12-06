def binary_search(num, list):
    size = len(list)
    min_dex = 0
    max_dex = size - 1
    mid_dex = int(size // 2) - 1
    while min_dex <= max_dex:
        if num == list[mid_dex]:
            return mid_dex
        elif num > list[mid_dex]:
            min_dex = mid_dex
            mid_dex = max_dex // 2
        else:
            max_dex = mid_dex
            mid_dex = max_dex // 2
    return -1

num = int(input("Enter number for search: "))
list =  [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
out = binary_search(num, list)
if out == -1:
    print("number not found.")
else:
    print(num, "is present at position", out + 1, "in list")
