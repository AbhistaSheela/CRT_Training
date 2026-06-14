'''unbounded knapsack the same item will be repeated again and again. once the object is 
neglected, it will get rejected. 
how to tell the difference between the unbounded and 0/1 knapsack?
Given a knapsack weight, say capacity and a set of n items with certain value vali and 
weight wti, the task is to fill the knap sack in such a way that we can get the maximum 
profit. This is different from the classical knapsack problem (0/1 knapsack). here we are allowed to use 
an unlimited number of instances of an item
examples:
input:: capacity=100 val[]=[1,30] wt[]=[1,50] 
output:: 100
explaination:: there are many ways to fill the knapsack
1)2 instances of 50 unit weight item
2)100 instances of 1 unit weight item
3)1 instance of 50 unit weight item and 50 instances of 1 unit weight items
We get maximum valuee with option 2'''

#recursion
'''def knapsackrec(i,capactiy,val,wt):
    if i==len(val):
        return 0
    #consider current item only if its weight is less than equal to maximum weight
    take=0
    if wt[i]<=capactiy:
        take=val[i]+knapsackrec(i,capactiy-wt[i],val,wt)
    noTake=knapsackrec(i+1,capactiy,val,wt)
    return max(take,noTake)
def knapsack(capactiy,val,wt):
    return knapsackrec(0,capactiy,val,wt)
val=[1,1]
wt=[2,1]
capacity=3
print(knapsack(capacity,val,wt))

#memo
def knapsackrec(i,capactiy,val,wt,memo):
    if i==len(val):
        return 0
    #if value is memoized
    if memo[i][capactiy]!=-1:
        return memo[i][capactiy]
    #consider current item only if its weight is less than equal to maximum weight
    take=0
    if wt[i]<=capactiy:
        take=val[i]+knapsackrec(i,capactiy-wt[i],val,wt,memo)
    notake=knapsackrec(i+1,capactiy,val,wt,memo)
    memo[i][capactiy]=max(take,notake)
    return memo[i][capactiy]
def knapsack(capacity,val,wt):
    memo=[[-1 for _ in range(capacity+1)]for _ in range(len(val))]
    return knapsackrec(0,capacity,val,wt,memo)
val=[1,1]
wt=[2,1]
capacity=3
print(knapsack(capacity,val,wt))

#table
def knapsack(capacity,val,wt):
    dp=[[0 for _ in range(capacity+1)]for _ in range(len(val)+1)]
#calculate maximum profit for each item index and knapsack
    for i in range(len(val)-1,-1,-1):
        for j in range(1,capacity+1):
            take=0
        if j-wt[i]>=0:
            take=val[i]+dp[i][j-wt[i]]
        notake=dp[i+1][j]
        dp[i][j]=max(take,notake)
    return dp[0][capacity]
val=[1,1]
wt=[2,1]
capacity=3
print(knapsack(capacity,val,wt))'''

'''Given a rod of length n inches and an array price[]. prince[i] denotes the value of 
piece of length i. The task is to determine the maximum value obtainable by cutting up 
the rod and selling the pieces
input: price = [1,5,8,9,10,17,17,20]
output: 22
explaination: The maximum obtainable value is 22 cutting the two piece of length 5+17
input: price=[3,5,8,9,10,17,17,20]
output: 24
explaination: The maximum obtainable value is 24 cutting the three piece of length 8+8+8'''

