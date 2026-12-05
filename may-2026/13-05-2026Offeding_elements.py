def find_offender(arr: list):
    for i in range(len(arr)):
        if arr[i] > arr[i+1]:
            if i == 0 or arr[i - 1] <= arr[i+1]:
                return i
            else:
                return i + 1
    return -1 
        
print(find_offender([1, 6, 2, 3, 4, 5]))