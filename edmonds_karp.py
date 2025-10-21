from collections import deque, defaultdict

INF = 10**9

class EdmondsKarp:
    def __init__(self, n):
        self.n = n
        self.cap = [[0]*n for _ in range(n)]
        self.adj = [[] for _ in range(n)]
        self.flow = [[0]*n for _ in range(n)]

    def add_edge(self, u, v, c):
        if v not in self.adj[u]:
            self.adj[u].append(v)
        if u not in self.adj[v]:
            self.adj[v].append(u)
        self.cap[u][v] += c 

    def max_flow(self, s, t):
        total = 0
        while True:
            parent = [-1]*self.n
            parent[s] = s
            q = deque([s])
            while q and parent[t] == -1:
                u = q.popleft()
                for v in self.adj[u]:
                    if parent[v] == -1 and self.cap[u][v] - self.flow[u][v] > 0:
                        parent[v] = u
                        q.append(v)
            if parent[t] == -1:
                break
            inc = INF
            v = t
            while v != s:
                u = parent[v]
                inc = min(inc, self.cap[u][v] - self.flow[u][v])
                v = u
            v = t
            while v != s:
                u = parent[v]
                self.flow[u][v] += inc
                self.flow[v][u] -= inc
                v = u
            total += inc
        return total

nodes = {}
names = []

def add_node(name):
    idx = len(names)
    names.append(name)
    nodes[name] = idx
    return idx

SS = add_node("SS")
T1 = add_node("T1")
T2 = add_node("T2")
W1 = add_node("W1")
W2 = add_node("W2")
W3 = add_node("W3")
W4 = add_node("W4")
S = {}
for i in range(1, 15):
    S[i] = add_node(f"S{i}")
TT = add_node("TT")

ek = EdmondsKarp(len(names))

ek.add_edge(SS, T1, INF)
ek.add_edge(SS, T2, INF)
for i in range(1, 15):
    ek.add_edge(nodes[f"S{i}"], TT, INF)

ek.add_edge(T1, W1, 25)
ek.add_edge(T1, W2, 20)
ek.add_edge(T1, W3, 15)

ek.add_edge(T2, W3, 15)
ek.add_edge(T2, W4, 30)
ek.add_edge(T2, W2, 10)

# W1
ek.add_edge(W1, S[1], 15)
ek.add_edge(W1, S[2], 10)
ek.add_edge(W1, S[3], 20)
# W2
ek.add_edge(W2, S[4], 15)
ek.add_edge(W2, S[5], 10)
ek.add_edge(W2, S[6], 25)
# W3
ek.add_edge(W3, S[7], 20)
ek.add_edge(W3, S[8], 15)
ek.add_edge(W3, S[9], 10)
# W4
ek.add_edge(W4, S[10], 20)
ek.add_edge(W4, S[11], 10)
ek.add_edge(W4, S[12], 15)
ek.add_edge(W4, S[13], 5)
ek.add_edge(W4, S[14], 10)

maxflow = ek.max_flow(SS, TT)
print("Max flow:", maxflow)


def f(u, v):
    return ek.flow[u][v]

in_T1_W = {
    "W1": f(T1, W1),
    "W2": f(T1, W2),
    "W3": f(T1, W3),
    "W4": 0
}
in_T2_W = {
    "W1": 0,
    "W2": f(T2, W2),
    "W3": f(T2, W3),
    "W4": f(T2, W4)
}

W_out = {
    "W1": {"S1": f(W1, S[1]), "S2": f(W1, S[2]), "S3": f(W1, S[3])},
    "W2": {"S4": f(W2, S[4]), "S5": f(W2, S[5]), "S6": f(W2, S[6])},
    "W3": {"S7": f(W3, S[7]), "S8": f(W3, S[8]), "S9": f(W3, S[9])},
    "W4": {"S10": f(W4, S[10]), "S11": f(W4, S[11]), "S12": f(W4, S[12]),
           "S13": f(W4, S[13]), "S14": f(W4, S[14])},
}

terminal_store = {"T1": defaultdict(int), "T2": defaultdict(int)}
for w in ["W1", "W2", "W3", "W4"]:
    inflow_T1 = in_T1_W[w]
    inflow_T2 = in_T2_W[w]
    inflow_total = inflow_T1 + inflow_T2
    if inflow_total == 0:
        continue
    for s, out in W_out[w].items():
        share_T1 = out * inflow_T1 / inflow_total
        share_T2 = out - share_T1
        terminal_store["T1"][s] += share_T1
        terminal_store["T2"][s] += share_T2


for t in ["T1", "T2"]:
    print(t)
    total = 0
    for i in range(1, 15):
        sname = f"S{i}"
        val = terminal_store[t][sname]
        print(f"  {sname}: {val}")
        total += val
    print("  Total:", total)