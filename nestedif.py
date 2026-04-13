a = int(input("enter first number: "))
b = int(input("enter second number: "))
c = int(input("enter third number: "))
d = int(input("enter fourth number: "))
if a>b:
    if a>c:
        if a>d:
            print("largest number is: ",a)
        else:
            print("largest number is: ",c)
    else:
        if c>d:
            print("largest number is: ",c)
        else :
            print("largest number is: ",d)
else:
    if b>c:
        if b>d:
           print ("largest number is: ",b)
        else:
           print("largest number is ", d)
    else:
      if c>d:
        print("largest number is: ",c)
      else:
        print("largest number is: ",d)
    
         
     
