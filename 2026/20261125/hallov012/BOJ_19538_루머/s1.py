import sys
from collections import deque
sys.stdin = open('input.txt')

n = int(input())
g = [[] for _ in range(n+1)]
need = [0] * (n+1)
cnt = [0] * (n+1)
ans = [-1] * (n+1)

for i in range(1, n+1):
    g[i] = list(map(int, input().split()))[:-1]
    need[i] = (len(g[i]) + 1) // 2

m = int(input())
start = list(map(int, input().split()))

que = deque()
for s in start:
    que.append(s)
    ans[s] = 0

while que:
    x = que.popleft()
    for nx in g[x]:
        if ans[nx] != -1:
            continue
        cnt[nx] += 1
        if cnt[nx] >= need[nx]:
            ans[nx] = ans[x] + 1
            que.append(nx)

print(*ans[1:])
