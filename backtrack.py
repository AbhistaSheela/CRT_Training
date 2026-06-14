'''def backtrack(start,path,nums,result):
    result.append(path[:])
    for i in range(start,len(nums)):
        path.append(nums[i]) #choose
        backtrack(i+1,path,nums,result) #explore
        path.pop()
def subsets(nums):
    result=[]
    backtrack(0,[],nums,result)
    return result
nums=[1,2,3]
print(subsets(nums))'''

'''
def combination(n,k):
    result=[]
    backtrack(1,[])
    def backtrack(start,path):
        if len(path)==k:
            result.append(path[:])
            return
        for i in range(start,n-1):
            path.append(i)
            backtrack(i+1,path)
            path.pop()
'''

def permute(s, answer=""):
    if len(s) == 0:
        print(answer)  
        return
    
    for i in range(len(s)):
        ch = s[i]  
        left_substr = s[:i] + s[i+1:]  
        permute(left_substr, answer + ch)  


string = "abc"
permute(string)
