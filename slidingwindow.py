#constant window
"""arr=[-1,2,3,3,4,5,-1]
k=4
left=0
right=k-1
sum1=sum(arr[0:k])
ms=sum1
n=len(arr)
while right<n-1:
    sum1-=arr[left]
    left+=1
    right+=1
    sum1+=arr[right]
    ms=max(ms,sum1)
print(ms)
# Output: 15"""

#longest subarray / substring where k<=14
"""arr=[2,5,1,10,10]
k=14 
left=0
right=0
sum1=0
maxlen=0
n=len(arr)"""
"""
while right<n: #O(N)
    sum1+=arr[right]
    while sum1>k: #O(sum1)
        sum1-=arr[left] 
        left+=1
    maxlen=max(maxlen,right-left+1)
    right+=1
print(maxlen) #O(N+sum1)"""
""" or:
while sum1<k and right<len(arr):
    right+=1
    sum1+=arr[right]  
    if sum1<=k:
        maxlen=max(maxlen,right-left+1)
    else:
        while sum1>k and left<=right:
            sum1-=arr[left]
            left+=1
        if sum1<=k:
            maxlen=max(maxlen,right-left+1)
print(maxlen)
"""
"""# optimal
while sum1<=k and right<n:
    sum1+=arr[right]
    if sum1>k:
        sum1-=arr[left]
        left+=1
    if sum1<=k:
        maxlen=max(maxlen,right-left+1)
    right+=1
print(maxlen) """
"""
#maximum points of cards (1423)
arr=[6,2,3,4,7,2,1,7,1]
k=4
sum1=sum(arr[0:k])
ms=0
left=0
right=k-1
n=len(arr)
j=n-1
for i in range(k-1,-1,-1):
    sum1-=arr[i]
    sum1+=arr[j]
    ms=max(ms,sum1)
    j-=1
print(ms)
# Output: 16

"""
"""
#longest substring without repeating characters (3)
s="cadbzabcd"
left=0
right=0
maxlen=0
arr=[-1]*256 #space complexcity is O(256) = O(1)
n=len(s)
while right<n: #time complexcity is O(n)
    if arr[ord(s[right])]!=-1 and arr[ord(s[right])]>=left:
        left=arr[ord(s[right])]+1
    arr[ord(s[right])]=right
    maxlen=max(maxlen,right-left+1)
    right+=1
print(maxlen)
"""
#or
"""dict1={} #space complexcity is O(n)
n=len(s)
while right<n: #time complexcity is O(n)
    if s[right] in dict1 and dict1[s[right]]>=left:
        left=dict1[s[right]]+1
    dict1[s[right]]=right
    maxlen=max(maxlen,right-left+1)
    right+=1
print(maxlen)
"""
"""
#maximum consecutive ones III (1004)
arr=[1,1,1,0,0,0,1,1,1,1,0]
k=2
left=0
right=0
maxlen=0
zero=0
n=len(arr)
while right<n:
    if arr[right]==0:
        zero+=1
    if zero>k:
        if arr[left]==0:
            zero-=1
        left+=1
    if zero<=k:
        maxlen=max(maxlen,right-left+1)
"""
""" 
    if arr[right]==0:
        zero+=1
        while zero>k:
            if arr[left]==0:
                zero-=1
            left+=1
        maxlen=max(maxlen,right-left+1)
    right+=1
print(maxlen)
"""

#fruits into baskets 
arr=["A","B","C","A","C"]
left=0
right=0
maxlen=0
dict1={}
n=len(arr)