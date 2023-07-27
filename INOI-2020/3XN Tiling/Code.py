M = 10**9 + 7
sz = 1 << 20

f = [0] * sz
g = [0] * sz
h = [0] * sz
t = [0] * sz

def solve(k, n):
    if k == 1:
        return n % 3 == 0
    if k == 2:
        return t[n]
    if k == 3:
        return f[n]

if __name__ == "__main__":
    f[1] = 1
    f[2] = 1
    f[3] = 2
    f[4] = 3
    g[1] = 0
    g[2] = 0
    g[3] = 0
    g[4] = 1
    h[1] = 0
    h[2] = 1
    h[3] = 1
    h[4] = 1
    t[1] = 0
    t[2] = 1
    t[3] = 1
    t[4] = 1

    for n in range(5, sz):
        f[n] = (f[n - 1] + f[n - 3] + 2 * g[n - 2]) % M
        g[n] = (h[n - 2] + g[n - 3]) % M
        h[n] = (f[n - 2] + h[n - 3]) % M
        t[n] = (t[n - 2] + t[n - 3]) % M

    t_cases = int(input())
    for _ in range(t_cases):
        k, n = map(int, input().split())
        print(solve(k, n))
