def bubble_sort(arr):
    n=len(arr)-1
    for i in range(n):
        for j in range(n-i):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp
    return arr
arr=[1,3,2,4,9,8]
print(bubble_sort(arr))


#arr[j],arr[j+1]=arr[j+1],arr[j] --swap