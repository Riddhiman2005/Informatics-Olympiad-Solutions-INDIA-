def dfs1(u, adj, vis):
    global emp, mn, mx
    vis[u] = 1
    emp += 1
    mn = min(mn, u)
    mx = max(mx, u)
    for k in adj[u]:
        if vis[k] == 0:
            dfs1(k, adj, vis)

def dfs2(u, adj, vis):
    global dist, flag, sum1, sum2
    vis[u] = 1
    for k in adj[u]:
        if vis[k] == 0:
            dist[k] = dist[u] + 1
            if flag == 0:
                sum1 += dist[k]
            elif flag == 1:
                sum2 += dist[k]
            dfs2(k, adj, vis)

if __name__ == "__main__":
    t = int(input())
    while t > 0:
        vis1 = [0] * 1000000
        vis2 = [0] * 1000000
        adj = [[] for _ in range(1000000)]
        n, m = map(int, input().split())
        for i in range(1, n + 1):
            vis2[i] = 0
            vis1[i] = 0
        dist = [0] * 1000000
        for i in range(1, m + 1):
            x, y = map(int, input().split())
            adj[x].append(y)
            adj[y].append(x)

        sum1 = 0
        sum2 = 0
        for i in range(1, n + 1):
            if vis1[i] == 0:
                src = 0
                emp = 0
                mn = float('inf')
                mx = 0
                dfs1(i, adj, vis1)
                if emp % 2 == 0:
                    src = mn
                    flag = 0
                    sum1 += 1
                else:
                    src = mx
                    flag = 1
                    sum2 += 1
                dist[src] = 1
                dfs2(src, adj, vis2)

        print(sum1, sum2)
        t -= 1
