x = tuple(map(int.input().split()))
k = int(input())
kq = x[k:]+x[:k]
print(kq)