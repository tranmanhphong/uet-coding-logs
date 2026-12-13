x = input().split()
y = input().split()
kq={}
for a in x:
  keyx, valuex = a.split(':')
  kq[keyx]=int(valuex)
for b in y:
  keyy, valuey = b.split(':')
  if keyy in kq:
    kq[keyx] += int(valuey)
  else:
    kq[keyy]= int(valuey)
kq= dict(sorted(kq.itemsZ()))
print(kq)
    
    