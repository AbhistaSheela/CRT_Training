#transpose matrix

def transpose(matrix):
        m=len(matrix) #rows
        n=len(matrix[0]) #columns
        res=[[0]*m for _ in range(n)]
        for i in range(m):
            for j in range(n):
                res[j][i]=matrix[m-1-i][j]
        
        print(res)

matrix=[[1,2,3],[4,5,6][7,8,9]]
transpose(matrix)

#mirror matrix
"""class Solution:
    def mirror(self, matrix: List[List[int]]) -> List[List[int]]:
        m=len(matrix) #rows
        n=len(matrix[0]) #columns
        res=[[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                res[i][j]=matrix[m-i-1][j]
        return res"""

