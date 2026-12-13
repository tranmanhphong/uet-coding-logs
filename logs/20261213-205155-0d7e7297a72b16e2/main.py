x= list(map(int,input().split()))
y= list(map(int,input().split()))
kq=[]
for a in x:
  if a in x and a  in y:
    kq.append(a)
print(kq)
    
    