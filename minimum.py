'''Given an array arr[] of size n, the task is to divide it into two sets S1 and S2 such 
that the absolute difference between their sums is minimum. If there is a set S with n 
elements, then if we assume sutset1 has m elements, Subset2 must have n-m elements and 
the value of abs(sum(Subset1)-sum(Subset2))'''
'''def mindifference(arr,n,sum_calclated,sum_total):
    if n==0:
        return abs((sum_total-sum_calclated))
    include=mindifference(arr,n-1,sum_calclated+arr[n-1],sum_total)
    exclude=mindifference(arr,n-1,sum_calclated,sum_total)
    return min(include,exclude)
def min_difference(arr):
    sum_total=0
    for num in arr:
        sum_total+=num
    return mindifference(arr,len(arr),0,sum_total)
arr=[1,6,11,5]
print(min_difference(arr))'''