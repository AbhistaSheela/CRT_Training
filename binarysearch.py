'''There are 4 variations in the binary search this one is the normal/simple one.
tc: O(log(n))'''
"""def binary(arr, target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            low=mid+1 #eliminate the left side space
        else:
            high=mid-1 #eliminate the right side space
    return -1
arr=list(map(int,input().split())) #The array of elements that are being read
target=int(input())
print(binary(arr,target))
"""


#lowerbound
'''smallest element in the array such that element is greater than or equal to x.'''

'''def lowerbound(arr,target):
    if target>arr[len(arr)-1]:
        return len(arr)
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            low=mid+1 #eliminate the left side space
        else:
            high=mid-1 #eliminate the right side space
    return low
arr=[10,20,30,40,50]
target=33
print(lowerbound(arr,target))
'''

'''def lowerbound(arr,target):
    ans=len(arr)
    low=0
    high=len(arr)-1
    while(low<=high):
        mid=(low+high)//2
        if arr[mid]>=target:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans
arr=[10,20,30,40,50]
target=90
print(lowerbound(arr,target))'''

'''upperbound: smallest element in the array such that the element is greater than x'''
'''def upperbound(arr,target):
    ans=len(arr)
    low=0
    high=len(arr)-1
    while(low<=high):
        mid=(low+high)//2
        if arr[mid]>target:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans
arr=[10,20,30,40,50]
target=22
print(upperbound(arr,target))'''

#ceil will return -1 when the target is greater but rest all is the same as lowerbound
'''def ceil(arr,target):
    ans=-1
    low=0
    high=len(arr)-1
    while(low<=high):
        mid=(low+high)//2
        if arr[mid]>=target:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans
arr=[10,20,30,40,50]
target=90
print(ceil(arr,target))'''

#floor: largest element in the array such that it is less than or equal to x
'''def floor(arr,target):
    ans=-1
    low=0
    high=len(arr)-1
    while(low<high):
        mid=(low+high)//2
        if(arr[mid]<=target):
            ans=mid
            low=mid+1 
        else:
            high=mid-1
    return ans'''

#search in rotated sorted array
'''
step 1: find the sorted half
step 2: check the element exists on the sorted half or not
'''

'''def rotated_sorted(arr,key):
    low=0
    high=len(arr)-1
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]==key):
            return mid
        elif(arr[low]<=arr[mid]):
            if(arr[low]<=key<=arr[mid]):
                high=mid-1
            else:
                low=mid+1
        elif(arr[mid]<=arr[high]):
            if(arr[mid]<=key<=arr[high]):
                low=mid+1
            else:
                high=mid-1
    return -1
arr=[7,8,9,1,2,3,4,5]
key=1
print(rotated_sorted(arr,key))'''

#find the element in sorted and rotated array, there may be duplicates in the array
'''def rotated_sorted(arr,key):
    low=0
    high=len(arr)-1
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]==key):
            return True
        elif(arr[mid]==arr[low] and arr[mid]==arr[high]):
            low+=1  
            high-=1
        elif(arr[low]<=arr[mid]):
            if(arr[low]<=key<=arr[mid]):
                high=mid-1
            else:
                low=mid+1
        elif(arr[mid]<=arr[high]):
            if(arr[mid]<=key<=arr[high]):
                low=mid+1
            else:
                high=mid-1
    return False
arr=[7,8,9,1,2,3,4,5]
key=1
print(rotated_sorted(arr,key))'''

#find minimum in rotated and sorted array
'''def minimum(arr):
    low=0
    high=len(arr)-1
    ans=float('inf')
    while(low<high):
        mid=(low+high)//2
        if arr[low]<=arr[mid]:
            if arr[low]<ans:
                ans=arr[low]
            low=mid+1
        elif arr[mid]<=arr[high]:
            if arr[mid]<ans:
                ans=arr[mid]
            high=mid-1
    return ans
arr=[7,8,9,2,4,5]
print(minimum(arr))'''

#index of minimum
'''def minimum(arr):
    low=0
    high=len(arr)-1
    ans=float('inf')
    index=0
    while(low<high):
        mid=(low+high)//2
        if arr[low]<=arr[mid]:
            if arr[low]<ans:
                ans=arr[low]
                index=low
            low=mid+1
        elif arr[mid]<=arr[high]:
            if arr[mid]<ans:
                ans=arr[mid]
                index=mid
            high=mid-1
    return index
arr=[7,8,9,2,4,5]
print(minimum(arr))'''

#binary search on answers: sqrt
'''def sqrtinbs(key):
    low=0
    high=key
    while(low<high):
        mid=(low+high)//2
        if mid*mid <= key:
            low=mid+1
        else:
            high=mid-1
    return high
print(sqrtinbs(27))'''

'''
from collections import deque
def bfs(adj):
    startNode=0
    visited=[0]*len(adj)
    if(visited[startNode]==0):
        visited[startNode]=1
    queue=deque([startNode])
    ans=[]
    while(len(queue)>0):
        node=queue.popleft()
        for connection in adj[node]:
            if(visited[connection]==0):
                visited[connection]=1
                queue.append(connection)
        ans.append(node)
    return ans
'''

'''
def dfs(self,adj):
    def depth_first(startNode,adj,visited,ans):
        ans.append(startNode)
        for node in adj[startNode]:
            if visited[node]==0:
                visited[node]=1
                depth_first(node,adj,visited,ans)
    visited=[0]*len(adj)
    ans=[]
    startNode=0
    if visited[startNode]==0:
        visited[startNode]=1
        depth_first(startNode,adj,visited,ans)
    return ans
'''

'''def winning(num_voters,votes):
    if num_voters==1:
        return votes[0]
    vote_count={}
    for vote in votes:
        vote_count[vote]=vote_count.get(v,0)+1
    max_votes=max(vote_count.values())
    for party, count in vote_count.items():
        if count==max_votes and count>num_voters//2:
            return party
    return -1
num_votes=int(input())
votes=list(map(int,input().split()))
print(winning(num_votes,votes))

def winning(num_voters, votes):
    
    if num_voters == 1:   # single vote case
        return votes[0]

    vote_count = {}
    for vote in votes:
        vote_count[vote] = vote_count.get(vote, 0) + 1

    # Find candidate with max votes
    party, count = max(vote_count.items(), key=lambda x: x[1])

    # Check if majority exists (> half of total votes)
    if count > num_voters // 2:
        return party
    return -1


# Input
num_voters = int(input())
votes = list(map(int, input().split()))
print(winning(num_voters, votes))'''


def vowel(s):
    vow={'a':0, 'e':0, 'i':0, 'o':0, 'u':0}
    
    for char in s:
        if char in vow:
            vow[char]+=1
    
    frq_vow=max(vow, key=vow.get)
    print(frq_vow) 

s=input()
vowel(s.lower())