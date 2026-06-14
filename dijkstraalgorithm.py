'''dijkstra algorithm 
is a greedy algorithm used to find the shortest path from a source node to all other nodes in a graph with non negative weights
when to use
when all edge weights are non negative
suitable for road networks navigation systems and routing problems 
not suitable for the graph contains negative edge weights
key concepts 
use a priority queu to always expand current shortest path
keep a distance array where disstance[i]=shortes distance from source to node i
use a visited set to avoid processing the same node multiple times
Time complexity
using binary head : O((V+E)logV)
using fibonacci heap: O(E+V logV)'''
'''class Solution:
    def findPermutation(self,s):
        def gen(i,s,used,curr,st):
            if i==len(s):
                st.add("".join(curr))
                return
            seen=set()
            for j in range(len(s)):
                if not used[j] and s[j] not in seen:
                    seen.add(s[j])
                    used[j]=True
                    curr.append(s[j])
                    gen(i+1,s,used,curr,st)
                    used[i]=False
        used=[False]*len(s)
        st=set()
        curr=[]
        s=sorted(s)
        gen(0,s,used,curr,st)
        return list(st)'''

def tsp_dp(distances):
    n=len(distances)
    VISITED_ALL=(1<<n)-1
    dp=[[-1 for _ in range(n)] for _ in range(1<<n)]
    def visit(mask,pos):
        if mask==VISITED_ALL:
            return distances[pos][0]
        if dp[mask][pos]!=-1:
            return dp[mask][pos]
        min_cost=float('inf')
        for city in range(n):
            if (mask & (1<<city))==0:
                new_cost=distances[pos][city]+visit(mask | (1<<city),city)
                if new_cost<min_cost:
                        min_cost=new_cost
        dp[mask][pos]=min_cost
        return min_cost
    return visit(1,0) 
distances=[
     [0,29,20,21],
     [29,0,15,17],
     [20,25,0,28],
     [21,27,28,0]
]
min_cost=tsp_dp(distances)
print("Minimum Cost:",min_cost)

