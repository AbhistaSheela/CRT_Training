class Graph:
    def __init__(self,vertices):
        self.vertices=vertices
        self.adj=[[0]*vertices for n in range(vertices)]
        self.adjlist={i:[]for i in range(vertices)}
    def addedge(self,u,v):
        self.adj[u][v]=1
        self.adj[v][u]=1
        self.adjlist[u].append(v)
        self.adjlist[v].append(u)
        #connections are on both sides and thats why the value is equal to 1
    def display(self,adj):
        for row in self.adj:
            print(row)
    def displaylist(self):
        for vertex, neighbors in self.adjlist.items():
            print(f"{vertex}: {neighbors}")
grph=Graph(4)
grph.addedge(0,1)
grph.addedge(2,3)
grph.display(grph.adj)
grph.displaylist()