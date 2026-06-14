'''def rec(num):
    if num<1:
        return 1
    print(num)
    rec(num-1)
rec(5)'''
'''
def fib(num):
    if num==1:
        return 0
    if num==2:
        return 1
    else:
        return fib(num-1)+fib(num-2)
print(fib(5))'''



'''def maximum(arr,n):
    if n==1:
        return arr[0]
    return max(arr[n-1],maximum(arr,n-1))
print(maximum([1,2,3,4,5],5))
'''

def parathesis(n):
    if n==0:
        return 
    if n!=0:
        print('(')
        parathesis(n-1)
        print(')')
        parathesis(n-1)
        return
parathesis(3)