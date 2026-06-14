""" given a non negative integer n your task is to set the kth bit of n(0) based indexing from the right side) setting a bit means turning it ON(ie setting it to 1) 
input : n=10 k=1 output: 10
input : n=10 k=2 output: 12
"""
"""n=int(input())
k=int(input())
mask=1<<k
n=n|mask
print(n)"""

""" def setkthbit(n,i):
    return n|(1<<i)
on leetcode"""
"""What it does:
this sets the ith bit of integer n to 1, regardless of what it was before. 
1) 1<<i: creates a number with only the ith bit set.
2) n|(1<<i): sets the ith bit of n to 1."""

"""turn ith bit to 1 to 0 and if it is 0 and if it 0 keep it as 0"""
"""def setkthbit(n,i):
    return n&~(1<<i)
n=10
i=1
print(setkthbit(n,i))"""

"""toggle :
def setkthbit(n,i):
    return n^(1<<i)"""
"""remove kth bit :
def setkthbit(n,i):
    return n&(n-1)"""

"""
Count the number of set bits in a n integer:
given a non negative integer n, write a program to count the number of bits that are set 
to 1 in the binary representation. you must implement this using bitwise operations.
"""