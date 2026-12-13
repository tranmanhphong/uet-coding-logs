x= list(map(int,input().split()))
kq=0
for i in range(1, len(x)):
  if x[i-1]<x[i]<x[i+1]:
    kq+=x[i]
print(kq)
    
  