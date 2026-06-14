'''The naive approach in python - or in programming language in general - refers to the 
most straight forward, simple, and oftem least optimized way of solving a problem. It's 
typically the solution that comes to mind, oftem written without consideing time and space 
complexcity
A naive solution:
saves the problem using brute force or direct logic
does not optimize for speed or memory
focuses more on correctness than performance
easy to understand , write and debug
why?
clarity first
baseline
small inputs
debugging and prototyping
competitive programming or interviews
where not to use?
large datasets or real time systems
performance and scalability are important then dont use
when better time / space complexicity program is applied'''

#in compattern.py for subsequence
#for sub string
def com(pattern,text):
    res=0
    m=len(pattern)
    n=len(text)
    for i in range(m):
        for j in range(n):
            curr=0
            while (i+curr)<m and (j+curr)<n and pattern[i+curr]==text[j+curr]:
                curr+=1
                res=max(res,curr)
    return res
           
text='abaababbaabab'
pattern='aba'
print(com(pattern,text))
