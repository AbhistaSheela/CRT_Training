def dfs(graph,start,visited=None):
    if visited is None:
        visited=set()
    visited.add(start)
    print(start, end=" ")
    for adj in range(len(graph)):
        if graph[start][adj]==1 and adj not in visited:
            dfs(graph,adj,visited)
graph=[[0,1,0,1],
       [1,0,1,0],
       [1,1,1,0],
       [0,0,0,1]]
dfs(graph,3)
#code