import sys
sys.stdin = open('input.txt')

def find(order):
    stack = []
    for i in order:
        while stack and h_list[stack[-1]] <= h_list[i]:
            stack.pop()
        cnt[i] += len(stack)

        if stack:
            j = stack[-1]
            if near[i] == -1 or abs(j - i) < abs(near[i] - i):
                near[i] = j

        stack.append(i)


n = int(input())
h_list = list(map(int, input().split()))

cnt = [0] * n
near = [-1] * n

find(range(n))
find(range(n-1, -1, -1))

for i in range(n):
    if cnt[i] == 0:
        print(0)
    else:
        print(cnt[i], near[i] + 1)


