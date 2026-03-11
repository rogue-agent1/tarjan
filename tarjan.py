#!/usr/bin/env python3
"""Tarjan's SCC algorithm. Input: 'src dst' per line (directed)."""
import sys, collections
g = collections.defaultdict(list); nodes = set()
for line in sys.stdin:
    p = line.split()
    if len(p)>=2: g[p[0]].append(p[1]); nodes.update(p[:2])
idx_counter, stack, on_stack = [0], [], set()
index, lowlink, sccs = {}, {}, []
def strongconnect(v):
    index[v]=lowlink[v]=idx_counter[0]; idx_counter[0]+=1
    stack.append(v); on_stack.add(v)
    for w in g[v]:
        if w not in index: strongconnect(w); lowlink[v]=min(lowlink[v],lowlink[w])
        elif w in on_stack: lowlink[v]=min(lowlink[v],index[w])
    if lowlink[v]==index[v]:
        scc = []
        while True:
            w=stack.pop(); on_stack.remove(w); scc.append(w)
            if w==v: break
        sccs.append(scc)
sys.setrecursionlimit(100000)
for v in nodes:
    if v not in index: strongconnect(v)
print(f"{len(sccs)} strongly connected components:")
for i,scc in enumerate(sccs): print(f"  SCC {i+1}: {', '.join(scc)}")
