print("""
    Program to find a sum of all the even number up to 50""")
i=1
sum=0
for i in range (1,51):
    if i%2==0:
        sum+=i
print(sum)
     
     

print("""
      program to write first  20 number and their squared numbers """)
i=1
for i in range (1,21):
    print(i**2)


print("""
      program to write to find sum of first odd number using while loop """)
#n=1

#sum=0
#while n<=20:
    #if n%2!=0:

        #sum+=n
        #n+=1

#print(sum)




print("""
      program to write to check if a number is divisible by 8 and 12 to 100 number """)
i=1

for i in range(1,101):
    if i%8==0 and i%12==0:
        print(i,"this number is divisible by 8 and 12  ") 



print("""
      program to write to create a billing system at  supermarket""")

name =input("Enter a name")
total =0
while True:
    print("enter a amout and quantity")
    amount= float(input("enter a amount :"))
    quantity= float(input("enter a quantity :"))
    total+=amount*quantity
    repeat=input('do you want to add more item? (yes/no) :')
    if repeat =="no" or repeat =="No":
        break
print("-"*40)
print( "Name:", name)
print("Amount to be paid:", total)
print("-"*40)
print("**********HAPPY SHOPPING*************")
    
repeat1=input("do you want to go to next customer? (yes/no)")

if repeat1=="no" or repeat =="No " :
    print("******THE END*******")