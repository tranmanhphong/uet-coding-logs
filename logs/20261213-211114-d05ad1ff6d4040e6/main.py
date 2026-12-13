x= list(map(int,input().split()))
for i in range(len(x)):
  if all(x[i]<x[i+1]):
    print('Tang')
  elif all(x[i+1]<x[i]):
    print('Giam')
  else:
    print('Vo danh')