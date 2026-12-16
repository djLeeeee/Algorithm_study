import sys
sys.stdin = open('input.txt')

n = int(input())
arr = list(map(int, input().split()))

left, right = 0, n-1
ans = 0

while left <= right:
    tmp = (right - left - 1) * min(arr[left], arr[right])
    ans = max(ans, tmp)
    if arr[left] < arr[right]:
        left += 1
    else:
        right -= 1

print(ans)