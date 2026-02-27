print("""
       FOR Statement  """)

n=int(input("enter a number here:"))
for i in range (1,11,2):
    print(n,"x",i,"=",n*i)
print(  " thank you ")

print("""
       WHILE Statement """)
m=0
while m<=5:
    print(m)
    m+=2

a=1 
b=7
while a<=5:
    print(a,"x",b,"=",a*b)
    a+=2

print("""
       WHILE true Statement """)
while True:
    num1 =int(input("Enter a number here:"))
    num2 =int(input("Enter a number here:"))
    print(num1+num2)
    repeat=input("do you want to stop the program :")
    if repeat == "yes":
        break
    

print("""
       Nested loops Statement """)
for i in range(1,6):
    for j in range (1,i+1):
        print(j,end =" ")
print()

print("""
       for loop with conditional Statement """)
for i in range(1,11):
    if i==3:
        print("add this song to the fav")
    else:
        print(i)
             
        












