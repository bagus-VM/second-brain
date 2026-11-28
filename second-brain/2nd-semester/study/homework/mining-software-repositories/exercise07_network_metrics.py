"""Developer social network metrics for exercise 7, task 1.2 — stdlib only.

    python3 exercise07_network_metrics.py            # built-in example graph
    python3 exercise07_network_metrics.py edges.csv   # your own graph, one "discussant,reporter" per line

networkx is not installed in the environment that produced the exercise notes, so the
four metrics are computed here directly: BFS for closeness, Brandes for betweenness,
edge counting on the undirected projection for the clustering coefficient.

Conventions (say them in the answer, every number depends on them):
  * edges are directed, discussant -> reporter, as task 1.1 defines them;
  * degree is normalised by N-1, so in/out degree live in [0,1];
  * closeness uses only reachable nodes and multiplies by (r-1)/(N-1) (networkx's
    wf_improved default), so a node that only reaches its own club scores low;
  * betweenness is normalised by (N-1)(N-2), the directed maximum; the start and end
    node of a path never earn credit, only the brokers in between;
  * the clustering coefficient is computed on the undirected projection,
    C(v) = 2*|E(N_v)| / (k_v*(k_v-1)), which is the lecture's definition.
"""
import csv
import sys

TOY = [("A", "B"), ("A", "C"), ("B", "A"), ("B", "C"), ("C", "A"), ("C", "B"),   # clique 1
       ("D", "E"), ("E", "D"), ("E", "F"), ("F", "E"), ("D", "F"), ("F", "D"),   # clique 2
       ("C", "D")]                                                              # the bridge


def adjacency(nodes, edges):
    adj = {v: [] for v in nodes}
    for u, v in edges:
        adj[u].append(v)
    return adj


def bfs(adj, s):
    dist = {s: 0}
    q = [s]
    while q:
        v = q.pop(0)
        for w in adj[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                q.append(w)
    return dist


def closeness(nodes, adj):
    n = len(nodes)
    out = {}
    for s in nodes:
        d = bfs(adj, s)
        total = sum(d.values())
        out[s] = (len(d) - 1) / total * ((len(d) - 1) / (n - 1)) if total else 0.0
    return out


def betweenness(nodes, adj):
    C = {v: 0.0 for v in nodes}
    for s in nodes:
        S, P = [], {v: [] for v in nodes}
        sigma, dist = dict.fromkeys(nodes, 0), dict.fromkeys(nodes, -1)
        sigma[s], dist[s] = 1, 0
        q = [s]
        while q:
            v = q.pop(0)
            S.append(v)
            for w in adj[v]:
                if dist[w] < 0:
                    dist[w] = dist[v] + 1
                    q.append(w)
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]
                    P[w].append(v)
        delta = dict.fromkeys(nodes, 0.0)
        while S:
            w = S.pop()
            for v in P[w]:
                delta[v] += sigma[v] / sigma[w] * (1 + delta[w])
            if w != s:
                C[w] += delta[w]
    return {v: C[v] / ((len(nodes) - 1) * (len(nodes) - 2)) for v in nodes}


def clustering(nodes, edges):
    und = {v: set() for v in nodes}
    for u, v in edges:
        und[u].add(v)
        und[v].add(u)
    C = {}
    for v in nodes:
        nb = und[v]
        k = len(nb)
        if k < 2:
            C[v] = 0.0
        else:
            C[v] = 2 * sum(1 for a in nb for b in nb if a < b and b in und[a]) / (k * (k - 1))
    return C, und


def self_check():
    tri = {"a": ["b", "c"], "b": ["a", "c"], "c": ["a", "b"]}
    tri_edges = [("a", "b"), ("b", "a"), ("a", "c"), ("c", "a"), ("b", "c"), ("c", "b")]
    assert all(abs(v) < 1e-12 for v in betweenness(list(tri), tri).values()), "clique betweenness != 0"
    assert all(v == 1.0 for v in clustering(list(tri), tri_edges)[0].values()), "clique clustering != 1"
    path = {"a": ["b"], "b": ["c"], "c": []}
    assert abs(betweenness(list(path), path)["b"] - 0.5) < 1e-12, "path betweenness != 0.5"
    assert abs(betweenness(list(path), path)["a"]) < 1e-12, "path endpoint betweenness != 0"
    assert abs(closeness(list(path), path)["a"] - 2 / 3 * 1.0) < 1e-12, "path closeness != 2/3"


def report(nodes, edges):
    adj = adjacency(nodes, edges)
    n = len(nodes)
    clo, btw = closeness(nodes, adj), betweenness(nodes, adj)
    clu, und = clustering(nodes, edges)
    strong = all(len(bfs(adj, v)) == n for v in nodes)
    print(f"{n} nodes, {len(edges)} directed edges, "
          f"{'strongly connected' if strong else 'NOT strongly connected'}")
    print(f"{'node':5s} {'out':>6s} {'in':>6s} {'close':>7s} {'betw':>7s} {'clust':>7s}  neighbours")
    for v in nodes:
        print(f"{v:5s} {len(adj[v]) / (n - 1):6.3f} "
              f"{sum(1 for u in nodes if v in adj[u]) / (n - 1):6.3f} "
              f"{clo[v]:7.3f} {btw[v]:7.3f} {clu[v]:7.3f}  {','.join(sorted(und[v]))}")
    avg = sum(clu.values()) / n
    print(f"average clustering coefficient = {avg:.4f}")
    print(f"max betweenness: {max(btw, key=btw.get)} = {max(btw.values()):.3f}; "
          f"nodes with betweenness 0: {[v for v in nodes if btw[v] == 0]}")
    return adj, und, clu


def hand_example(node, adj, und):
    nb = sorted(und[node])
    k = len(nb)
    links = [(a, b) for i, a in enumerate(nb) for b in nb[i + 1:] if b in und[a]]
    print(f"\nclustering coefficient of {node}: neighbours {nb} ({k}), "
          f"{len(links)} shared edge(s) of {k * (k - 1) // 2} possible")
    print(f"  linked: {links}")
    print(f"  C({node}) = 2*{len(links)}/({k}*{k - 1}) = {2 * len(links) / (k * (k - 1)):.4f}")


def main():
    self_check()
    if len(sys.argv) > 1:
        with open(sys.argv[1], newline="") as f:
            rows = [r for r in csv.reader(f) if len(r) >= 2 and r[0] != "discussant"]
        edges = [(r[0].strip(), r[1].strip()) for r in rows]
        nodes = sorted({x for e in edges for x in e})
    else:
        edges, nodes = TOY, sorted({x for e in TOY for x in e})
    adj, und, clu = report(nodes, edges)
    hand_example("C" if "C" in nodes else nodes[0], adj, und)


if __name__ == "__main__":
    main()
