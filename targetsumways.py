'''464: you are given an integer array nums and an integer target you want to build an 
expression out of nums by adding of the symbols + and - before each integer in nums and 
then concatenate all the integer 
for example if nums=[2,1] you can add a + before 2 and a - before 1 and concatenate them
to build the expression +2-1
nums=[1,1,1,1,1] target=3 output=5'''

def findtargetsum(arr,nums,target):
    total=sum(arr)
    if (total+target)%2!=0 or abs(total)>target:
        return 0
    subset=(total+target)//2
    dp=[0]*(target+1)
    dp[0]=1
    for i in arr:
        for j in range(subset,i-1,-1):
            dp[j]+=dp[j-i]
    return dp[subset]
arr=[1,1,1,1,1]
target=3
nums=7
print(findtargetsum(arr,nums,target))