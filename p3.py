               #PYTHON ASSIGNMENT NO. 3

#Is there number divisible by 5?
n = int(input("Enter a number:"))
if n % 5 == 0:
    print(n, "is divisible by 5")
else:
    print(n, "is not divisible by 5")


#Are they eligible to cast the vote?
age = int(input("Enter age:"))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


#find smallest number between two numbers.
a = int(input("First number:"))
b = int(input("Second number:"))
if a<b:
    print("Smallest=", a)
else:
    print("Smallest=", b)


#find smallest number between three numbers.
a = int(input("First number:"))
b = int(input("Second number:"))
c = int(input("Third number:"))
if a<=b and a<=c:
    print("Smallest=", a)
elif b<=a and b<=c:
    print("Smallest=", b)
else:
    print("Smallest=", c)


#Is there number Positive and Even?
n = int(input("Enter a number:"))
if n>0 and n%2==0:
    print("Positive and even")
else:
    print("Not (positive and even)")


#Is he pass or fail?
marks = int(input("Enter marks:"))
if marks>=40:
    print("Pass")
else:
    print("Fail")


#Is the letter Uppercase or Lowercase?
ch = input("Enter a letter:")
if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
else:
    print("Not a letter")


#Is number lie between 1 to 100?
n = int(input("Enter a number:"))
if 1<=n<=100:
    print("Lies between 1 and 100")
else:
    print("Does not lie between 1 and 100")


#chech the vowel without using in.
ch = input("Enter a character:").lower()
if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
    print("Vowel")
else:
    print("Not a vowel")


#Try Max of 3 with inputs:(10,10,5), (7,9,9), (-2,-8,-4).
def max_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c

print(max_of_three(10,10,5))
print(max_of_three(7,9,9))
print(max_of_three(-2,-8,-4))


    
