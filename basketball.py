def basketball(N,K,A):
    A=[0]+A
    max_score=0
    current_score=0
    for i in range(1,K+1):
        current_score+=i*A[i]
    max_score=current_score
    for i in range(K+1,N+1):
        current_score-=sum(A[i-K:i])
        current_score+=K*A[i]
        max_score=max(max_score,current_score)
    return max_score
N=5
K=2
A=[1,2,3,4,5]
print(basketball(N,K,A))
'''arr = list(map(int,input().split()))'''


def basketball(N,K,A):
    A=[0]+A
    max_score=0
    current_score=0
    for i in range(1,K+1):
        current_score+=i*A[i]
    max_score=current_score
    for i in range(K+1,N+1):
        current_score-=sum(A[i-K:i])
        current_score+=K*A[i]
        max_score=max(max_score,current_score)
    return max_score
N=int(input())
K=int(input())
A=list(map(int,input().split()))
print(basketball(N,K,A))

def count_collisions(N,A):
    collisions = 0
    stack = []
    for direction in A[:N]:
        if direction == 1:
            stack.append(1)
        elif direction == -1:
            if stack:
                collisions += 1
                stack.pop()
    return collisions

def chocolates_for_A(n, jars):
    total_A = 0

    for chocolates in jars:
        # Number of full rounds of 3 chocolates picked (A,B,C)
        full_rounds = chocolates // 3
        # Remaining chocolates after full rounds
        remainder = chocolates % 3

        # A always gets one chocolate per full round
        total_A += full_rounds

        # If remainder >= 1, A also gets the first chocolate of the remaining
        if remainder >= 1:
            total_A += 1

    return total_A


# Example usage:
n = int(input("Enter number of jars: "))
jars = list(map(int, input("Enter chocolates in each jar: ").split()))

print("Total chocolates A gets:", chocolates_for_A(n, jars))

def chocolates(n,jar):
    total_A=0
    for chocolates in jar:
        full_rounds=chocolates//3
        remainder=chocolates%3
        total_A+=full_rounds
        if remainder>=1:
            total_A+=1
    return total_A
n=int(input())
jars=list(map(int,input().split()))
print(chocolates(n,jars))


def max_solved(N,P):
    total=240
    remaining=total-P
    if remaining <= 0:
        return 0
    def time_for(k):
        return 5*k*(k+1)//2
    low=0
    high=N
    ans=0
    while low<=high:
        mid=(low+high)//2
        if time_for(mid) <=remaining:
            ans=mid
            low=mid+1
        else:
            high=mid-1
    return ans
N=int(input())
P=int(input())
print(max_solved(N,P))