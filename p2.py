               #PYTHON ASSIGNMENT NO. 2

#Do numbers ka substraction aur multiplication program likho.
a = int(input("First number:"))
b = int(input("Second number:"))
print("Substraction =", a-b)
print("Multiplication =", a*b)


#Circle ka area calulate karo , Radius = 5.
import math
radius = 5
area = math.pi*radius*radius
print("Area of circle =", area)


#Rectangle ka area find karo, length = 12, breadth = 6 ke
length = 12
breadth = 6
area = length*breadth
print("Area of rectangle =", area)


#0C aur 100C ko Fahrenheit mein convert karo.
for c in [0,100]:
    f=(c*9/5)+32
    print(c, "C=", f, "F")


#Challenge : Fahrenheit se Celsius conversion program likho.
f = float(input("Enter temperature in Fahrenheit:"))
c = (f-32)*5/9
print(f, "F=", round(c, 2), "C")
