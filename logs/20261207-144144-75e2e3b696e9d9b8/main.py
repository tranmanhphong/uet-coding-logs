x= list(map(int,input().split()))
p=0
n=0
z=0
for i in range(len(x)):
  if x[i]>0:
    p+=1
  elif x[i]<0:
    n+=1
  elif x[i]==0:
    z+=1
ketqua={'positives': p,'negatives': n,'zeros': z}
print(ketqua)
    
    
    