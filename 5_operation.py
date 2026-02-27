
print("         ****Arithmetic Operator****        ")

a=34
b=2
#Arithmetic Operator
print("a + b = ",a+b) # addition 
print("a - b = ", a-b) #subtraction
print("a * b =", a*b) # mulitipication 
print("a / b =", a/b) # Division
print("a % b =", a % b) # Modulus
print("a // b =", a // b) # Floor Division (answer jo hai vo quotient hai)
print("a ** b =", a ** b) # Exponentation (power wala hai)



print("         ****Conditional Operator****      ")

# Coditional Operators
print(a>4)
print(a<4)
print(a<=4)
print(a>=4)
print(a==4)
print(a==34)
print(a!=34)


print("         ****Logical Operator****       ")

# Logical Operatpors
c= True
d= False

print("         ****AND Operator****           ")
 # AND operator
print( c and c)
print( c and d)
print( d and c)
print( d and d)

print( True and True)
print( True and False)
print( False and True)
print( False and False)

print("         ****OR Operator****           ")

# OR Operator
print( True or True)
print( False or True)
print( False or True)
print( False or False)

print("         ****NOT Operator****          ")

# NOT operator
print(not(True))
print(not(False))

print("         ****Assignment Operator****    ")

# Assignment Operator
a=32 
print(a)
a-=3
print(a)
a+=4
print(a)
a*=5
print(a)
a/=2
print(a)
a%=2
print(a)
a**=4
print(a)
a//=4
print(a)

print("         ****Identity Operator****       ")

x= 123
y="123"
print(x is y)

print("         ****Bitwise Operator (Binary number wala)****                             ")
print("         ****AND Operator****                             ")
print(bin(14))
m=10
n=8
print(m & n)

print("         ****OR Operator****                             ")
print(m^n)

print("         ****Zero fill left shift Operator****                        ")
print(10>>1)
print(10>>2)
print(10>>3)
print(10>>4)

print("         ****Zero fill right shift Operator****         ")
print(10<<1)
print(10<<2)
print(10<<3)
print(10<<4)

print("         ****Membership Operator****                    ")
p="Baba tillu"
print("B"in p )
print("c" not in p)