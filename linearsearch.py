def linear(arr, x): 
    for i in range(len(arr)): 
        if arr[i] == x: 
            return True
    return False
arr=[1,2,3,4,5,6]
print(linear(arr,4))
