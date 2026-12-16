import sys
sys.stdin = open('input.txt')

input = sys.stdin.readline

n = int(input())

degree = [0] * (n+1)
edges = []

for _ in range(n-1):
    u, v = map(int, input().split())
    edges.append((u, v))
    degree[u] += 1
    degree[v] += 1

d, g = 0, 0

# ㄷ모양의 수
for u, v in edges:
    # 각 정점에서 연결된 간선에서 한개씩 고르기
    d += (degree[u] - 1) * (degree[v] - 1)

for k in degree[1:]:
    if k >= 3:
        # nC3 -> 연결된 간선 중 3개를 고르는 경우의 수
        g += k * (k - 1) * (k - 2) // 6

if d > 3 * g:
    print('D')
elif d < 3 * g:
    print('G')
else:
    print('DUDUDUNGA')