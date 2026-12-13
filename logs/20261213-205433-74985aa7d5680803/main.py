x= list(map(int,input().split()))
y= list(map(int,input().split()))
kq=[]
for i in range(set(x)):
  for j in range(set(y)):
    if x[i]==y[j]:
      kq.append(x[i])
    else:
      kq=[]
print(kq)
    
    