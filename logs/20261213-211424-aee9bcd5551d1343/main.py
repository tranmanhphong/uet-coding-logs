x= list(map(int,input().split()))
if all(x[i]<x[i+1] for i in range(len(x)-1)):
  print('Tang')
elif all(x[i+1]<x[i] for i in range(len(x)-1)):
  print('Giam')
else:
  print('Vo danh')
