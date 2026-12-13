x = input().split()
y = input().split()
kq={}
for a in x:
  keyx, valuex = a.split(':')
  for b in y:
    keyy, valuey = b.split(':')
    if keyx == keyy:
      value = valuex + valuey
      kq[keyx]=[]
      kq[keyx].append(value)
print(kq)
    
