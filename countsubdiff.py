def count_sumdiff(n,arr,d):
    MOD=10**9+7
    total=sum(arr)
    if (d+total)%2!=0 or total<d:
        return 0
    target=(d+total)//2
    dp=[0]*(target+1)
    dp[0]=1
    for i in arr:
        for j in range(target,i-1,-1):
            dp[j]=(dp[j]+dp[j-i])%MOD
    return dp[target]
arr=[1,6,11,5]
n=len(arr)
d=1
print(count_sumdiff(n,arr,d))