def so(a, b):
  gt=a
  a=b
  b=gt
  return a, b
a, b = map(int,input().split())
print(*so(a, b))