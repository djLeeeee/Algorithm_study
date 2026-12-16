import sys, heapq
sys.stdin = open('input.txt')

input = sys.stdin.readline

def dijkstra():
    dist = [sys.maxsize] * (n+1)
    dist[1] = 0
    que = [(0, 1)]

    while que:
        d, x = heapq.heappop(que)
        if d > dist[x]:
            continue
        if x == n:
            return d
        for nx, k in arr[x]:
            wait = (k - d % m) % m
            nd = d + wait + 1
            if nd < dist[nx]:
                dist[nx] = nd
                heapq.heappush(que, (nd, nx))

n, m = map(int, input().split())
arr = [[] for _ in range(n+1)]

for i in range(m):
    a, b = map(int, input().split())
    arr[a].append((b, i))
    arr[b].append((a, i))

print(dijkstra())