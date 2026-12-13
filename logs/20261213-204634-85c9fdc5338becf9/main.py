x= tuple(map(int,input().split()))
y= []
z= []
for items in x:
  if items%2==0:
    y.append(items)
  else:
    z.append(items)
chan= tuple(y)
le= tuple(z)
print(chan)
print(le)
    