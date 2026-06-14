def insertion(arr):
    n=len(arr)
    for i in range(1,n):
        t=arr[i]
        j=i-1
        while j>=0 and t<arr[j]:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=t
    return arr
arr=[5,3,4,5,3,9,9]
print(insertion(arr))