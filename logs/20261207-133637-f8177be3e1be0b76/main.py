x=list(map(int,input().split()))
newlist=[]
for item in x:
  if item not in newlist:
    newlist.append(item)
print(newlist)

