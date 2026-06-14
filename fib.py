#top down method
'''def fib_memo(n,memo={}):
    if n in memo:
        return memo[n]
    if n<=1:
        return n
    memo[n]=fib_memo(n-1,memo)+fib_memo(n-2,memo)
    return memo[n]
n=int(input())
print(fib_memo(n,memo={}))'''
#bottom up O(n)
'''def fib_tab(n):
    if n<=1:
        return n
    dp=[0]*(n+1)
    dp[1]=1
    for i in range(2,n+1):
        dp[i]=dp[i-1]+dp[i-2]
    return dp[n]
n=int(input())
print(fib_tab(n))'''
#the most optimized version of fib
def fib_optimized(n):
    if n<=1:
        return n
    a,b=0,1
    for i in range(2,n+1):
        a,b=b,a+b
    return b
n=int(input())
print(fib_optimized(n))

