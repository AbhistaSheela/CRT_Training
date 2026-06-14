'''knapsack is similar to your backpack. it has a weight limit and a set of items that can be used
to fill the backpack. each item has a weight and a value. the goal is to find the best combination
of items that will maximize the value without exceeding the weight limit. 
It has three types those are 0-1 knapsack, fractional knapsack and unbounded knapsack
steps : 1) base condition 2) recursive case 3) memoization 
0-1 knapsack:
given weights and values of n items, put them in a knapsack of capacity W to get the maximum total value.
if you can insert then 0 or else 1
fractional knapsack:
given weights and values of n items, put them in a knapsack of capacity W to get the maximum total value.
if you can insert then 0 or else fractional value (will come under the greedy approach so it wont be able to use the dp approach)
unbounded knapsack:
given weights and values of n items, put them in a knapsack of capacity W to get the maximum total value.
if you can insert then 0 or else infinite. The same item is added continously '''
'''def knapsack(wt,val,W,n):
    if n==0 or W==0:
        return 0
    if wt[n-1]>W:
        return knapsack(wt,val,W,n-1)
    else:
        return max(val[n-1]+knapsack(wt,val,W-wt[n-1],n-1),knapsack(wt,val,W,n-1))
weights=[3,4,6,5]
values=[2,3,1,4]
capacity=8
n=len(weights)
result=knapsack(weights,values,capacity,n)
print(result)'''

'''def knapsack_dp(wt,val,W,n):
    dp=[[0 for i in range(W+1)] for j in range(n+1)]
    for i in range(n+1):
        for w in range(W+1):
            if wt[i-1]<=w:
                dp[i][w]=max(val[i-1]+dp[i-1][w-wt[i-1]],dp[i-1][w])
            else:
                dp[i][w]=dp[i-1][w]
    return dp[n][W]

wt=[1,3,4,5]
val=[1,4,5,7]
W=7
n=len(wt)
print(knapsack_dp(wt,val,W,n))'''

def knapsack_memo(wt,val,W,n,dp):
    if n==0 and W==0:
        return 0
    if dp[n][W]!=-1:
        return dp[n][W]
    if wt[n-1]<=W:
        include=val[n-1]+knapsack_memo(wt,val,W-wt[n-1],n-1,dp)
        exclude=knapsack_memo(wt,val,W,n-1,dp)
        dp[n][W]=max(include,exclude)
    else:
        dp[n][W]=knapsack_memo(wt,val,W,n-1,dp)
    return dp[n][W]
wt=[1,3,4,5]
val=[1,4,5,7]
W=7
n=len(wt)
dp=[[-1 for _ in range(W+1)] for _ in range(n+1)]
result=knapsack_memo(wt,val,W,n,dp)
print(result)
