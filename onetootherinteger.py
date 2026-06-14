"""you are given two non negatvie integer start and goal, in one operation, you can flip a single bit in the 
binary representation of the integer start.
your task is to determine the minimum number of bit flips required to convert start into goal."""

"""def min_bit_flips(start, goal):
    count = 0
    for i in range (32):
        if (start & (1 << i)) != (goal & (1 << i)): #can be written as start^goal&(1<<i)
            count += 1
    return count
start=10
goal=7
print(min_bit_flips(start,goal))

BITWISE"""

"""start=10
goal=7
count=0
start=start^goal
res=bin(start).count('1')
print(res)

BRUTE FORCE"""

"""def min_bit_flips(start, goal):
    return bin(start ^ goal).count('1')
start=10
goal=7
print(min_bit_flips(start,goal))"""

start=10
goal=7
ans=start^goal
cnt=0
while(ans!=0):
    rem=ans%2
    if (rem==1):
        cnt+=1
    ans=ans//2
print(cnt)

