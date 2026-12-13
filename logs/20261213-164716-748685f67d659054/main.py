x= input().split()
kq={}
for items in x:
  key, value = items.split(':')
  key, value = value, key
  kq[value]=[]
  kq[value].append(key)
print(kq)
  