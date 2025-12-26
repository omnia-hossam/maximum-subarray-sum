def naive_maximum_subarray(arr):
    n = len(arr)
    max_sum = float('-inf')

    for i in range(n):
    
        for j in range(i, n):
            current_sum = 0

            for k in range(i, j + 1):
                current_sum += arr[k]

            if current_sum > max_sum:
                max_sum = current_sum

    return max_sum

array = [4,12,8,-5,-7,4,22,-4,-3,-22,1,-1,-5,4,6,9,5,-22,3,-10]
result = naive_maximum_subarray(array)

print("Maximum Subarray Sum:", result) 