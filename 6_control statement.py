print("     ****IF Statement****   ")
#if Statement
age=32
if(age>18):
    print("you can drive")
    print("Thank you")

print("End a Program")



print("     ****IF-ELSE Statement****   ")
#if else Statement
if(age>18):
    print("you can egilible to give vote")
else:
    print("you connot give a vote") 



print("     ****IF-ELIF-ELSE Statement****   ")
  #if elif Statement
agee=int(input("Enter a number"))
if(agee>18):
    print("you can drive")
elif(agee==18):
    print("lets schedule an interview")    
elif(agee==0):
    print("Hey you are just born")
else:
    print("Sorry you cannot drive")

print("     ****Nested IF Statement****   ") 
marks=87

if marks >= 80:
    print("you will get a new phone")
    if marks>=95:
        print("you can go to a trip")
else:
    print("no phone for a month")

print("     ****Short Hand IF Statement****    ")
# this is the one line statement 
if marks>=90: print("you will get a new phone")

print("     ****Short hand  IF-ELse Statement****   ")
print("you will go to a trip") if marks>=90 else print("no phone for a phone") 