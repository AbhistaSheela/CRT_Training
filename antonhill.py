'''def count_collisions(directions):
    collisions = 0
    n = len(directions)
    for i in range(n):
        if directions[i] == 1:
            for j in range(i + 1, n):
                if directions[j] == -1:
                    collisions += 1
    return collisions

# Example usage
n = 5
directions = [1, -1, 1, -1, 1]
print(count_collisions(directions)) '''

'''def count_collisions(directions):
    stack = []
    collisions = 0

    for direction in directions:
        if direction == 1:
            stack.append(1)  # Ant going right, possible future collision
        elif direction == -1:
            if stack:
                collisions += 1
                stack.pop()  # Simulate one collision

    return collisions

# Example usage
directions = [1, -1, 1, -1, 1]
print(count_collisions(directions))  # Output: 2'''

'''There is a ant on your balcony.It wants to leave the rail so sometimes it moves right and sometimes it moves left until it gets exhausted.Given an integer array A of size N which consists of integer 1 and -1 only representing ant's moves.

Where 1 means ant moved unit distance towards the right side and -1 means it moved unit distance towards the left .Your task is to find and return the integer value representing how many times the ant reaches back to original starting position.'''

'''There is a ant on your balcony.It wants to leave the rail so sometimes it moves right and sometimes it moves left until it gets exhausted.Given an integer array A of size N which consists of integer 1 and -1 only representing ant's moves.

Where 1 means ant moved unit distance towards the right side and -1 means it moved unit distance towards the left .Your task is to find and return the integer value representing how many times the ant reaches back to original starting position.

Note:

    Assume 1-based indexing
    Assume that the railing extends infinitely on the either  sides


Input Format:

input1 : An integer value N representing the number of moves made by the ant.

input2 : An integer array A consisting of the ant's moves towards either side

Sample Input

5

1 -1 1 -1 1 

Sample Output

2'''

def count_returns_to_origin(N, A):
    position = 0
    count = 0

    for i in range(N):
        position += A[i]
        if position == 0:
            count += 1  # Returned to origin

    return count

# Sample Input
N=int(input())
A=list(map(int, input().split()))

# Sample Output
print(count_returns_to_origin(N, A))  # Output: 2
