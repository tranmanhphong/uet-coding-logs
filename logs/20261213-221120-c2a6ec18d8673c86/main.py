n= int(input())
D = {}
for i in range(n):
  key,value = input().split()
  D[key]=int(value)
k = int(input())
R = {}
for key in D:
  if D[key]>k:
    R[key] = D[key]
if len(R) ==0:
  print('EMPTY')
else:
  for key in sorted(R):
    print(key,R[key])
