def sum_of_digits(n):
  dem=0
  while n>0:
    dem=dem+n%10
    n=n//10
  return dem
n= int(input())
print(sum_of_digits(n))
    