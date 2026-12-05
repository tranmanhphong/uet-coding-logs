def is_isomorphic(a, b):
    for i in range(len(a)):
      for j in range(i+1,len(a)):
        if (a[i]==a[j]) != (b[i]==b[j]):
          return False
    return True
      

a, b = input().split()
print(is_isomorphic(a, b))