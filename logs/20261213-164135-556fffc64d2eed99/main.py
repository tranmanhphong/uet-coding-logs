x= list(map(int,input().split()))
kq=()
dem=1
for item in x:
  if item not in kq:
    kq.append(item)
  else:
    dem+=1
print(dem)
    
  
  
  