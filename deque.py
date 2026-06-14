from collections import deque
dq=deque()
dq.append(10)
dq.appendleft(20)
print("Deque",dq)
print("Popped:",dq.pop())
print("Popped left", dq.popleft())
print("Deque",dq)

