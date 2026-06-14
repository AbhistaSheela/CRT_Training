#count vowels in a string
"""
def vols(str):
    vol=['a','i','o','e','u','A','E','I','O','U']
    count=0
    for i in str:
        if i in vol:
            count+=1
    print(count)
str="hekialodd"
vols(str)
"""

def expand_string(str):
    res="" 
    i=0
    while i<len(str):
        if str[i].isdigit():
            num=0
            while i<len(str) and str[i].isdigit():
                num=num*10+int(str[i])
                i+=1
            if i<len(str):
                res+=str[i]*(num)
                i+=1
        else:
            res+=str[i]
            i+=1
    print(res)
str="4a3b1c"
expand_string(str)