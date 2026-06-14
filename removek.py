def rkn(num,k):
    if k>=len(num):
        return 
    stack=[]
    for digit in num:
        while k and stack and stack[-1]>digit:
            stack.pop()
            k-=1
        stack.append(digit)
    if k:
        stack=stack[:-k]
    while stack and stack[0]:
        stack.pop()
    return "".join(stack)==0
num=input()
k=int(input())
sn=rkn(num,k)
print(sn)
