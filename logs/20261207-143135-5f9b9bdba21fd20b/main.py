x = input().split()
y={}
for item in x:
  k,v= item.split(":")
  if k not in y:
    y[k]=[]
  y[k].append(v)
print(y)

