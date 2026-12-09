         #PYTHON ASSIGNMENT NO. 1

#take a value and print its type using type().
x = 10
print(type(x))
print(type(3.14))
print(type("h1"))


#convert user input to int and add two numbers.
a = int(input("First number:"))
b = int(input("Second number:"))
print("Sum =", a + b)


#print ASCII/Unicode code points of A, Z, a, z and digits using ord().
for ch in "AZaz0123456789":
    print(ch, ord(ch))


#Take a number such as 65 and print its character using chr().
n = 65
print(chr(n))


#Create examples of list, tuple, set and dictionary and print their types.
my_list = [1,2,3]
my_tuple = (1,2,3)
my_set = {1,2,3}
my_dict = {"name": "Ravi", "age": 20}

print(type(my_list))
print(type(my_tuple))
print(type(my_set))
print(type(my_dict))
 

#Encode a string using UTF-8 and decode it back.
s = "Namaste मराठी "
encoded = s.encode("utf-8")
print(encoded)
decoded = encoded.decode("utf-8")
print(decoded)


#show that 0.1 + 0.2 is not exactly equal to 0.3 and explain why.
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)

import math
print(math.isclose(0.1 + 0.2, 0.3))


#show that True + True equals 2, then explain why this happens in Python.
print(True + True)
print(True == 1)
print(isinstance(True, int))
