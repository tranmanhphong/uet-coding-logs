x= tuple(map(int,input().split()))
k = int(input())
k=k%len(x)
newlist=x[k:]+x[:k]
print(newlist)
