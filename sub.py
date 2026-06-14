'''Given an integer array nums return true if you can partition the array into two subsets 
such that the sum of the elements in both subsets in equal or flase otherwise'''
def subsum(nums):
    total_nums=sum(nums)
    if total_nums%2!=0:
        return False
    target=total_nums//2
    dp=[False]*(target+1)
    dp[0]=True
    for num in nums:
        for current_sum in range(target,num-1,-1):
            dp[current_sum]=dp[current_sum-num] or dp[current_sum]
            #include or exclude (if you want number of partitions, you have to add + instead of 'or')
    return dp[target]
arr=[1,5,11,5]
print(subsum(arr))
