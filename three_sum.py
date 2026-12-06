
def three_sum(array):
    array.sort()
    output_list = []
    for i in range(0, len(array) - 2):
        if array[i] > 0:
            break
        left = i + 1
        right = len(array) - 1
        while left < right:
            sum = array[i] + array[left] + array[right]
            if sum < 0:
                left += 1
            elif sum > 0:
                right -= 1
            else:
                temp = [array[i], array[left], array[right]]
                left += 1
                right -= 1
                if temp not in output_list:
                    output_list.append(temp)

    return output_list

array = [int(x) for x in input("Enter integers by space: ").split()]
output = three_sum(array)
print(output)