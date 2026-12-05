'''
분리집합 (disjoint set)-KRUSKAL 알고리즘에서 cycle 방지
'''
class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)] #처음에 각 vertex는 자기 자신이 부모임(루트) 

    def find(self, x):
        while x != self.parent[x]: #자기 자신이 부모(루트)인 vertex를 찾을때까지 부모 탐색
            x = self.parent[x]
        return x #자신의 루트를 리턴

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY: #서로 루트가 다르면 다른 집합에 속해있음
            self.parent[rootY] = rootX #Y의 집합의 루트가 X집합 루트의 자식이 됨

class Edge:
    def __init__(self, u, v, weight): #u-v를 잇는 edge
        self.u = u
        self.v = v
        self.weight = weight

class Vertex:
    def __init__(self, id):
        self.id = id
        self.edges = [] #해당 정점의 모든 edge들

class Graph:
    def __init__(self, n): #n개 정접으로 이루어진 그래프
        self.vertices = [Vertex(i) for i in range(n)] #모든 정점의 집합
        self.edges = [] #모든 edge의 집합

    def add_edge(self, u, v, weight, directed=False): #그래프의 edge를 저장
        u = ord(u) - ord('A')
        v = ord(v) - ord('A')
        edge = Edge(u, v, weight) # u-v 와 연결된 edge
        self.edges.append(edge) #edge집합에 추가
        self.vertices[u].edges.append(edge) #u 정점의 edge집합에 추가 u->v
        if not directed: #방향이 없으면 v->u도 추가 (u<->v)
            self.vertices[v].edges.append(edge)

'''
모든 edge들을 정렬하고 가중치가 낮은 edge부터 MST에 추가, cycle이 형성되지 않도록.
시간복잡도 O(ElogV)
'''
def Kruskal(G):
    MST = []
    sortedEdge = sorted(G.edges, key=lambda x:x.weight) #그래프의 모든 edge가 들어있는 리스트를 weight기준으로 정렬
    dset = DisjointSet(len(G.vertices)) #disjointset의 노드 수는 그래프의 vertex수
    for e in sortedEdge: #정렬된 edge 리스트에서 가중치가 가장작은 edge의
        if dset.find(e.u) != dset.find(e.v): #두 vertex가 같은 집합이 아니라면
            MST.append(e) #MST에 추가
            dset.union(e.u,e.v) #두 vertex를 같은 집합으로 만들기
    return MST
'''
임의의 노드를 루트로 잡고 각 vertex에서 MST까지의 최단경로와 연결노드 정보를 저장. 최단경로 중 가장 작은 값을 가지는 노드를 MST에 추가
시간복잡도 O(ElogV) - 우선순위 큐 사용 시
'''
def Prim(G, root):
    MST = []
    n = len(G.vertices) #정점의 개수
    d = [float('inf')]*n #각 정점에서 MST까지의 최소 비용 - inf 로 초기화
    d[root] = 0 
    tree = [x for x in range(n)] #MST로 이어지는 경로 정점 저장 - 초기화는 각자 자신 
    
    while len(MST)<n: #MST집합에 모든 정점이 들어갈때까지
        u = -1
        min_d = float('inf')
        for v in G.vertices: 
            v = v.id #vertex 객체 대신 index로
            if v not in MST and d[v]<min_d: #MST에 있지 않은 정점중 d가 가장 작은 정점(u)찾기
                min_d = d[v]
                u = v
        MST.append(u) #u는 MST에 추가됨 
        for e in G.vertices[u].edges: #u에 연결된 edge들. e.v/e.u가 u에 연결된 정점들
            #e.u 와 e.v중 u가 아닌게 v
            if u==e.u:
                v=e.v
            else:
                v=e.u
            if v not in MST and e.weight < d[v]: #v가 MST에 속하지 않았고 u와 연결된 edge의 가중치가 현재 MST와 이어지는 최저 가중치보다 적다면
                d[v] = e.weight #u와 연결된 edge가 MST로의 최소비용
                tree[v] = u #u를 통해 MST로 이어짐
    return tree #MST의 연결 정보 반환

'''
임의의 노드를 루트로 잡고 각 vertex에서 루트까지의 최단경로와 연결노드 정보를 저장. 최단경로 중 가장 작은 값을 가지는 노드를 MST에 추가
시간복잡도 O(ElogV) - 우선순위 큐 사용 시
prim과의 차이점: directed graph에서 사용, MST까지의 최단거리가 아닌 루트까지의 누적 최단거리를 이용함
'''
def Dijkstra(G, root):
    S = []
    n = len(G.vertices) #정점의 개수
    d = [float('inf')]*n #각 정점에서 루트까지의 최소 비용 - inf 로 초기화
    d[root] = 0 
    prev = [x for x in range(n)] #루트로 이어지는 이전 정점 저장 - 초기화는 각자 자신 
    
    while len(S)<n: #S집합에 모든 정점이 들어갈때까지
        u = -1
        min_d = float('inf')
        for v in G.vertices: #그래프에 속한 정점 중
            v = v.id #vertex 객체 대신 index로
            if v not in S and d[v]<min_d: #S에 있지 않은 정점중 d가 가장 작은 정점(u)찾기
                min_d = d[v]
                u = v
        S.append(u) #u는 MST에 추가됨 
        for e in G.vertices[u].edges: #u에 연결된 edge들. e.v가 u에 연결된 정점들
            v=e.v
            #v가 S에 속하지 않았고 u를 통한 경로가 현재 루트까지의 최소경로 보다 짧다면
            if v not in S and d[u] + e.weight < d[v]: 
                d[v] = d[u] + e.weight #u를 통한 경로가 최소경로
                prev[v] = u #u를 통해 루트로 이어짐
    return d, prev #연결 정보, 비용 반환

if __name__ == '__main__':
    graph = Graph(9)
    graph.add_edge('B','A',35)
    graph.add_edge('B','F',150)
    graph.add_edge('B','C',126)
    graph.add_edge('A','E',247)
    graph.add_edge('C','D',117)
    graph.add_edge('C','F',162)
    graph.add_edge('C','G',220)
    graph.add_edge('E','H',98)
    graph.add_edge('F','E',82)
    graph.add_edge('F','H',120)
    graph.add_edge('F','G',154)
    graph.add_edge('G','I',106)
    dgraph = Graph(9)
    dgraph.add_edge('B','A',35, directed=True)
    dgraph.add_edge('B','F',150, directed=True)
    dgraph.add_edge('B','C',126, directed=True)
    dgraph.add_edge('A','E',247, directed=True)
    dgraph.add_edge('C','D',117, directed=True)
    dgraph.add_edge('C','F',162, directed=True)
    dgraph.add_edge('C','G',220, directed=True)
    dgraph.add_edge('E','H',98, directed=True)
    dgraph.add_edge('F','E',82, directed=True)
    dgraph.add_edge('F','H',120, directed=True)
    dgraph.add_edge('F','G',154, directed=True)
    dgraph.add_edge('G','I',106, directed=True)

    tree = Prim(graph, ord('B')-ord('A'))
    print('Prim-연결 노드 정보')
    print([chr(x+ord('A')) for x in tree])
    d, prev = Dijkstra(dgraph, ord('B')-ord('A'))

    print('Dijkstra')
    print(f'최소 비용{d}')
    print(f'이전 노드{[chr(x+ord('A')) for x in prev]}')
