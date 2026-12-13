x= list(map(int,input().split()))
kq= {}
for items in x:
  if items not in kq:
    kq[items]=1
  else:
    kq[items] +=1
print(kq)
    