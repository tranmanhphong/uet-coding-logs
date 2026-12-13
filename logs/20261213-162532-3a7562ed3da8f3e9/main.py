x= list(map(int,input().split()))
k= int(input())
kq= []
sum = 0
for i in range(len(x)):
  for j in range(i+1,len(x)):
    if x[i]+x[j]==k:
      kq.append((x[i], x[j]))
print(kq)
  
