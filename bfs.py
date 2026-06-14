#bfs of adjency list
def bfs(graph,start):
    n=len(graph)
    visited=[False]*n
    q=[start]
    visited[start]=1
    while q:
        root=q.pop(0)
        print(root,end=" ")
        for i in graph[root]:
            if not visited[i]:
                visited[i]=True
                q.append(i)
graph=[
    [0,1],
    [1,0],
    [0,1,2]
]
bfs(graph,2)
#for graph add: graph[root][i]==1 and change the graph varible in the main.