ten=input()
sinhnhat=input()
namhientai=int(input())
kq={}
namsinh = int(sinhnhat.split("-")[2])
tuoi = namhientai-namsinh
if tuoi<0:
  print("Calculated age is negative (" + str(tuoi) +")!")
else:
  kq["name"]= ten
  kq["age"]=tuoi
  print(kq)
  
