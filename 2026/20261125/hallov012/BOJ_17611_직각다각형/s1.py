import sys
sys.stdin = open('input.txt')

n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]

offset = 500000
size = offset * 2 + 1

h = [0] * size
v = [0] * size

for i in range(n):
    x1, y1 = points[i]
    x2, y2 = points[(i+1)%n]

    # 수직
    if x1 == x2:
        s = min(y1, y2) + offset
        e = max(y1, y2) + offset
        h[s] += 1
        h[e] -= 1
    # 수평
    else:
        s = min(x1, x2) + offset
        e = max(x1, x2) + offset
        v[s] += 1
        v[e] -= 1

ans = 0
h_sum = 0
v_sum = 0

for i in range(size):
    h_sum += h[i]
    v_sum += v[i]
    ans = max(ans, h_sum, v_sum)

print(ans)




