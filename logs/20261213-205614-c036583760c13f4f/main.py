x= list(map(int,input().split()))
y= list(map(int,input().split()))
kq=[]
for item in x:
  if item in y and item not in kq:
    kq.append(item)
  else:
    kq=[]
print(kq)