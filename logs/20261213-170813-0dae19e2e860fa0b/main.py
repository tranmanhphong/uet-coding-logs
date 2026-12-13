x= list(map(int,input().split()))
x.sort()
max_x = 0
kq = 0
for a in x:
  if x.count(a)>max_x:
    max_x = x.count(a)
    kq=a
print(kq)
    
  
  
  