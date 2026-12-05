def so(a, b):
  if a>b:
    return a
  elif b>a:
    return b
a, b = map(int,input().split())
if so(a, b)==a:
  print(a)
else:
  print(b)