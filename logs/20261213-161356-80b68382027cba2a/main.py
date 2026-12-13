x = eval(input())
y = eval(input())
kq={}
for keyx, valuex in x.items():
  kq[keyx]=valuex
for keyy, valuey in y.items():
  if keyy in kq:
    kq[keyy] += valuey
  else:
    kq[keyy] = valuey
kq = dict(sorted(kq.items()))
print(kq)

  
    