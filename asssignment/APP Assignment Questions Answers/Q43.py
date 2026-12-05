# Question 43: Find Euler Path
# Question
# You are given an undirected graph with n vertices labeled from 0 to n-1 and a list of edges edges[i]
# = [u, v]. Determine whether the graph contains an Euler Path and print: degree of each node, odd
# degree nodes, starting node, and Euler Path sequence (if exists).
# Constraints: 1 ≤ n ≤ 1000
# Example 1: n = 4, edges = [[0,1],[1,2],[2,0],[1,3]] → true, Start: 1, Path: 1 -> 0 -
# > 2 -> 1 -> 3
# Example 2: n = 4, edges = [[0,1],[1,2],[2,3]] → true, Start: 0, Path: 0 -> 1 -> 2 ->
# 3
# Example 3: n = 4, edges = [[0,1],[2,3]] → false

from collections import defaultdict

def find_euler_path(n, edges):
    adj = defaultdict(list)
    deg = [0] * n
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
        deg[u] += 1
        deg[v] += 1

     print("Node Degrees:")
     for i in range(n):
         print(f"{i} -> {deg[i]}")

     odd_nodes = [i for i in range(n) if deg[i] % 2 == 1]
     print("Odd Degree Nodes:", odd_nodes)

     if len(odd_nodes) not in (0, 2):
         print("Euler Path Exists: false")
         return

    start = odd_nodes[0] if odd_nodes else next((i for i in range(n) if
deg[i] > 0), 0)
    used = [False] * len(edges)
    stack = [start]
    path = []

     while stack:
         u = stack[-1]
         while adj[u] and used[adj[u][-1][1]]:
             adj[u].pop()
         if adj[u]:
             v, eid = adj[u].pop()
             used[eid] = True
             stack.append(v)
         else:
             path.append(stack.pop())

     if len(path) != len(edges) + 1:
         print("Euler Path Exists: false (graph is disconnected)")
     else:
         path.reverse()
         print("Euler Path Exists: true")
         print("Start Node:", start)
         print("Euler Path:", " -> ".join(map(str, path)))

find_euler_path(4, [[0,1],[1,2],[2,0],[1,3]])
