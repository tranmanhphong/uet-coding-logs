x= input().split()
kq={}
for items in x:
  key, value = items.split()
  key, value = value, key
  kq[value]=key
print(kq)
  
  