def dfs(graph,start,visited=None):
    if visited is None:
        visited=set()
    visited.add(start)
    print(start, end=" ")
    for adj in graph[start]:
        if adj not in visited:
            dfs(graph,adj,visited)
graph = {0: [1, 2],
         1: [3, 4],
         2: [1]}
dfs(graph,3)



