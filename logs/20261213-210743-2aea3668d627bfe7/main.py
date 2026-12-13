x= list(map(int,input().split()))
for i in range(len(x)):
  if x[i]<x[i+1]:
    print('Tang')
  elif x[i+1]<x[i]:
    print('Giam')
  else:
    print('Vo danh')