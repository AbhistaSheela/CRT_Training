
#second minimum and maximum
"""def secmin(arr):
    if len(arr)<2:
        return 0
    min1=max1=arr[0]
    for num in arr:
        if num<min1:
            min1=num
        if num>max1:
            max1=num
    min2=float('inf')
    max2=float('-inf')
    for num in arr:
        if min1<num<min2:
            min2=num
        if max1>num>max2:
            max2=num
    if min1==max1:
        return 
    if min2==max2:
        print("no 2nd min")
    else:
        print(min2)
    if max2==float('-inf'):
        print('no second max')
    else:
        print(max2)
arr=[3,1,4,1,5,9,2]
print(secmin(arr))

"""
#using sort
"""
def secmin(arr):
    uniq=list(set(arr))
    if len(arr)<2:
        return 0
    uniq.sort()
    min2=uniq[1]
    max2=uniq[-2]
    print(min2,max2)
"""
#reverse of an array
"""def rev(arr):
    left=0
    right=len(arr)-1
    while left<right:
        arr[left],arr[right]=arr[right],arr[left]
        left+=1
        right-=1
    print(arr)
arr=[1,2,3,4,5,6]
rev(arr)"""

#move 0s to right
"""def zeros(arr):
    count=0
    for num in range(len(arr)):
        if arr[num]!=0 and arr[count]==0:
            arr[num],arr[count]=arr[count],arr[num]
        if arr[count]!=0:
            count+=1
    print(arr)
arr=[5,1,0,7,0]
zeros(arr)

def move(nums):
    idx=0
    for i in range(len(nums)):
        if nums[i]!=0:
            nums[idx]=nums[i]
            idx+=1
    for i in range(idx.len(nums)):
        nums[i]=0"""

#rotating the array
"""def rotate(arr,k):
    n=len(arr)
    k=k%n
    arr[:]=arr[-k:]+arr[:-k]
    print(arr)
arr=[1,2,3,4,5,6,7,8,9]
k=5
rotate(arr,k)"""

"""def rotate(arr,k):
    left=0
    right=len(arr)-1
    while left<right:
        for i in len(range(arr)):
            arr[left-count],arr[right-count]=arr[right-count],arr[left-count]
        count+=1
        k-=1
    print(arr)
arr=[1,2,3,4,5,6,7,8,9]
k=3
rotate(arr,k)"""

"""nums=[1,2,3,4,5,6,7,8,9]
k=5
n=len(nums)
k=k%n
def rev(left,right):
    while left<right:
        nums[left],nums[right]=nums[right],nums[left]
        left+=1
        right-=1
rev(0,n-1)
rev(0,k-1)
rev(k,n-1)"""

def removedups(arr):
    i=0
    for j in range(i+1,len(arr)):
        if arr[i]!=arr[j]:
            i+=1
            arr[i]=arr[j]
    return i+1  