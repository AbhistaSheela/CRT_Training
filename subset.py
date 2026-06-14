'''def subset_sun(arr,n,target):
    if target==0:
        return True
    if n==0:
        return False
    if arr[n-1]>target:
        return subset_sun(arr,n-1,target)
    return subset_sun(arr,n-1,target-arr[n-1]) or subset_sun(arr,n-1,target)
arr=[2,3,7,8,10]
n=len(arr)
target=11
print(subset_sun(arr,n,target))'''

'''def subset_sum(arr,n,target):
    dp=[[False for _ in range (target+1)] for _ in range(n+1)]
    for i in range(1,n+1):
        dp[i][0]=True
    for i in range(1,n+1):
        for j in range(1,target+1):
            if arr[i-1]<=j:
                dp[i][j]=dp[i-1][j] or dp[i-1][j-arr[i-1]]
            else:
                dp[i][j]=dp[i-1][j]
    return dp[n][target]
arr=[2,3,7,8,10]
n=len(arr)
result=subset_sum(arr,n,11)
print(result)'''

def knapsack_memo(arr,n,target,dp):
    if target==0:
        return True
    if n==0:
        return False
    if dp[n][target]!=-1:
        return dp[n][target]
    if arr[n-1]<target:
        include=knapsack_memo(arr,n-1,target-arr[n-1],dp)
        exclude=knapsack_memo(arr,n-1,target,dp)
        dp[n][target]=include or exclude
    else:
        dp[n][target]=knapsack_memo(arr,n-1,target,dp)
    return dp[n][target]
arr=[2,3,7,8,10]
n=len(arr)
target=11
dp=[[-1 for _ in range(target+1)] for _ in range(n+1)]
result=knapsack_memo(arr,n,target,dp)
print(result)

        