def dfs(graph, start):
    visited = set()
    def dfs_visit(vertex):
        if vertex not in visited:
            visited.add(vertex)
            for neighbor in graph[vertex]:
                dfs_visit(neighbor)
    dfs_visit(start)
    return visited
graph=[[1,0,0,1],
       [0,1,1,0],
       [1,0,0,1],
       [0,0,0,1]]
print(dfs(graph,1))
#ai