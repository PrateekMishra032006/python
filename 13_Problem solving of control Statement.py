# Program to print whether the number is positive or not;

print(" program to check if a number is positive  ")
number= int(input("enter a number "))
if number>0:
    print("the number",number ,"is a positive number")
if number<0:
     print("the number",number ,"is a negative number")
print("       thank you      ")   

#Program to Check whether a number is odd or even;

print(" Program to check whether a number is odd or even ")
number1=int(input("Enter a number"))
if number1%2==0:
     print("The Number ",number1,"is a even ")
if number1%2!=0:
      print("The Number ",number1,"is a odd")
   
# Program  to create area Calculator 
print(" program to create area calculator ")
print("""press 1 to get the area of square
      press 2 to get the area of rectangle
      press 3 to get the area of circle
      press 4 to get area of triangle """)
choice=int(input("Enter a number between 1-4:"))
if choice==1:
     side=float(input("enter a sides of square"))
     area= side**2
     print("the area of square is ", area)
elif choice==2:
     length=float(input("Enter a length"))
     breadth=float(input("Enter a bradth"))
     area1=length*breadth
     print("the area of rectangle is ",area1)    
elif choice==3:
     radius=float(input("Enter a radius"))
     area2= (22/7)*(radius**2)
     print("the area of circle is",area2)
elif choice==4:
     base=float(input("Enter a base"))
     height= float(input("Enter a heigth"))
     area3= (1/2)*base*height
     print("the area of triangle",area3)
else:
     print("Index Out Of Bound")     


print("program check whetheer the passed letter is a vowel or not" )
letter= input("Enter a letter here:")
if (letter in "aeiou") or (letter in "AEIOU") :
     print("it is a vowel")
else:
     print("it is not  a vowel")


print("program to check if a number is a single digit number ,2- digit number and so on ..,up tp 5 digit")
num= int(input("enter a number here up to 5 digits :"))

if num>=0 or num<=9 :
     print("this number is a single digit ", num)
elif num>=10 or num<=99 :
     print("this number is a double digit number", num)
elif num>=100 or num<=999 :
     print("this number is triple digit number",num)
elif num>=1000 or num<=9999 :
     print("this number is four digit number", num)
elif num>=10000 or num<=99999 :
     print("the number five digit number", num)
else :
     print("index out bound")     