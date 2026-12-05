def is_perfect_number(x):
  dem=0
  for i in range(1,x):
    if x%i==0:
      dem+=i
  if dem==x:
    return True
  return False
x= int(input())
if is_perfect_number(x):
  print(True)
else:
  print(False)
      