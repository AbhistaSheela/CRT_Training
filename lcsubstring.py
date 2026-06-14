'''def lcs(x,y,m,n):
    if m==0 or n==0 or x[m-1]!=y[n-1]:
        return 0
    return 1+lcs(x,y,m-1,n-1)
def maxstr(x,y):
    res=0
    m=len(x)
    n=len(y)
    for i in range(1,m+1):
        for j in range(1,n+1):
            res=max(res,lcs(x,y,i,j))
    return res
x='abcefg'
y='abdekz'
m=len(x)
n=len(y)
print(maxstr(x,y))'''

'''def maxCommStr(x,y):
    m=len(x)
    n=len(y)
    lcs=[[0]*(n+1) for _ in range(m+1)]
    res=0
    for i in range(1,m+1):
        for j in range(1,n+1):
            if x[i-1]==y[j-1]:
                lcs[i][j]=lcs[i-1][j-1]+1
                res=max(res,lcs[i][j])
            else:
                lcs[i][j]=0
    return res
s1='abcdxyz'
s2='xyzabcd'
print(maxCommStr(s1,s2))'''

'''Space optimization can often be applied to DP problems by keeping track of only a 
few pervious values instead of an entire table'''

def longestCommonSubstr(s1,s2):
    m=len(s1)
    n=len(s2)
    #create a 3d array to store the previous values
    prev=[0]*(n+1) 
    #res=0
    max_length=0
    end_length=0
    for i in range(1,m+1):
        curr=[0]*(n+1)
        for j in range(1,n+1):
            if s1[i-1]==s2[j-1]:
                curr[j]=prev[j-1]+1
                #res=max(res,curr[j])
                if curr[j]>max_length:
                    max_length=curr[j]
                    end_length=i
            else:
                curr[j]=0
        prev=curr
    longeststring=s1[end_length-max_length:end_length]
    return longeststring
s1="abcdxyz"
s2="xyzabcd"
print(longestCommonSubstr(s1,s2))
