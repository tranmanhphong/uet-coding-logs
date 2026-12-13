x= list(map(int,input().split()))
kq= {}
dem = 0
for items in x:
  if items not in kq:
    dem+=1
    kq[items]=dem
print(kq)
    