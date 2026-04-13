a = int(input("enter first number: "))
b = int(input("enter second number: "))
c = int(input("enter third number: "))
d = int(input("enter fourth number: "))
min1 = a if a<b else b
min2= min1 if min1 < c else c
minimum= min2 if min2 < d else d

print("minimum number is:",minimum)