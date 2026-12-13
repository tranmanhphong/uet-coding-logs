x = input().split()
k = int(input())
kq = {}
for i in range(0,len(x),2):
  if int(x[i+1]) > k:
    kq[x[i]]=int(x[i+1])
print(kq)
              
  
  