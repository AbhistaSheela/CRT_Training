"""n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()"""
"""rows=5
for i in range(rows,0,-1):
    print("*"*i)"""


"""rows=5
for i in range(1,rows+1):
    print(" "*(rows-i),end="")
    for j in range(i):
        print("*",end=" ")
    print()

for i in range(rows-1,0,-1):
    print(" "*(rows-i),end="")
    for j in range(i):
        print("*",end=" ")
    print()"""


"""print()
print()
nums=1
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(nums,end=" ")
        nums+=1
    print()
"""
"""rows=5
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(chr(96+j),end=" ")
    print()"""
"""
def fact(n):
    return 1 if n==0 else n*fact(n-1)
n=5
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for j in range(i+1): 
        print(fact(i)//(fact(j)*fact(i-j)),end=" ")
    print()
"""

"""hollow square"""
"""
rows=5
print("* "*rows)
for i in range(1,rows-1):
    print("*"+" "*(rows+1)+" "+ "*")
print("* "*rows) 

for i in range(1,rows+1):
    for j in range(1,rows+1):
        if (i==1 or i==rows or j==1 or j==rows):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()"""

"""hollow triangle"""
"""rows=5
for i in range(1,rows+1):
    print(" "*(rows-i),end=" ")
    for j in range(1,i+1):
        if(i==1 or j==1 or j==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(rows-1,0,-1):
    print(" "*(rows-i),end=" ")
    for j in range(1,i+1):
        if(i==1 or i==rows or j==1 or j==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""
n=5
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        if(i==1 or j==1 or j==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(n-1,0,-1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        if(i==1 or i==n or j==1 or j==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""
def print_b(size):
    # Outer loop iterates through each row of the pattern
    for i in range(size):
        # Inner loop iterates through each column within the current row
        for j in range(size // 2 + 1):  # Adjust column range for the desired width
            # Print '*' for the vertical line on the left side
            if j == 0: 
                print('*', end='')
            # Print '*' for the top, middle and bottom horizontal bars
            elif (i == 0 or i == size // 2 or i == size - 1) and j < size // 2:
                print('*', end='')
            # Print '*' for the right curved edges
            elif (j == size // 2) and (i != 0 and i != size // 2 and i != size - 1):
                print('*', end='')
            # Print space for other positions
            else:
                print(' ', end='')
        print()  # Move to the next line after completing a row
print_b(7)  # Example with a size of 7 rows

"""
"""
n=10
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        if(i==1 or j==1 or j==i or i==n/2+1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""
rows=5
for i in range(1,rows):
    for j in range(1,rows+1):
        if (i==1 or i==rows or j==1 or j==rows-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""
rows=5
for i in range(rows):
    for j in range(rows//2+1):
        if j==0 or j==rows//2 and i!=0:
            print("*",end=" ")
        elif i==0 and j!=0 and j!=rows//2:
            print("*",end=" ")
        elif i==j//2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""
n=5
for i in range(n):
    for j in range(n//2+1):
        if j==0:
            print("*",end=" ")
        elif i==0 or i==n//2 or i==n-1 and j<n//2:
            print("*",end=" ")
        elif j==n//2 and i!=0 and i!=n//2 and i!=n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""

"""star pattern"""
n=5
for i in range(n+1):
    print(" "*(n-i-1),end=" ")
    for j in range(2*i+1):
        print("*",end=" ")
    print()