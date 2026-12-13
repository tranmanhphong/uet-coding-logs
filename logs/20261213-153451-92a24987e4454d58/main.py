x = tuple(map(int.input().split()))
k = int(input())
kq = ()
kq = x[k:]+x[:k]
print(kq)