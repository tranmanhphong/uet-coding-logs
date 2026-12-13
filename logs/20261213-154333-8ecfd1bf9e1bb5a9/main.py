x = input().split()
kq = {}
for item in x:
  key, value = item.split(':')
  if key not in kq:
    kq[key] = []
  kq[key].append(value)
print(kq)