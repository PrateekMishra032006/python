#1. program to display a person's name ,age, and address in three different line
PersonName = "Prateek Mishra"
print(PersonName)
age = "19"
print(age)
address= "Naini , prayagraj"
print(address)

# for random person also he/she enter a detail it start showing
print("               ***detail information*****                           ")
PersonName1 = str(input("Enter a name"))
print(PersonName1)
age1= int(input("Enter a number"))
print(age1)
address1= str(input())
print(address1)

print("          ****Swapping *****                               ")
#2. program to swap two variable
a=2
b=3
c=a
a=b
b=a
print(a,b) 
# swap of variables using 2 variables logic 
# above a=2,b=3; 
# after swapping b=2,a=3;

b = a-b 
# b = 2-3 = -1
a = a - b
# a = 2 - (-1) =3
b = a + b
# b = 3 + (-1) = 2
print (a,b)

print("        ***int to float***                ")
#3. program to convert a float into integer.
x=2
print (type(x))
y= float(x)
print(type(y))


print("          ****Identity card*****                      ")
#4. program to take from a student for ID -card and then print it in different lines.
name1 = "Prateek Mishra "
print(name1)
AdmissionNumber =3139
print(AdmissionNumber)
Class = "12"
print(Class)
DOB = "01-03-2006"
print(DOB)
MoblieNo= 7394020279
print(MoblieNo)
# even make anyone of the student when put detail and then identity card will ready instantly















# 5.Program to take number input from user and then convert into float variable
m=int(input("Enter a number"))
n=float(m)
print(n)