def fib(n):
  if n==0:
    return 0
  elif n==1:
    return 1
  elif n>=2:
    f0=0
    f1=1
    for i in range(2,n+1):
      fn=f0+f1
      f0=f1
      f1=fn
    return fn
    
      

n = int(input())
print(fib(n))