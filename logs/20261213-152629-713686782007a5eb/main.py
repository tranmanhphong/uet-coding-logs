x = list(map(int,input().split()))
sum = 0
kq = []
for i in range(len(x)):
  sum += x[i]
  kq.append(sum)
  i+=1
print(kq)
  
  
  
  