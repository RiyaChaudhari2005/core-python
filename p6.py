                          #PYTHON ASSIGNMENT NO. 6

#Take a starting and ending range from the user and print all prime numbers in that range.
sr = int(input("Start:"))
er = int(input("End:"))

for n in range(sr, er + 1):
    if n>1:
        for i in range(2, n):
            if n%i==0:
                break
        else:
            print(n)


#Store the prime numbers of the same range in a list and print the total count.
sr = int(input("Start:"))
er = int(input("End:"))
primes =[]

for n in range(sr, er + 1):
    if n>=1:
         for i in range(2, n):
            if n%i==0:
                break
         else:
            primes.append(n)

print("Primes", primes)
print("Total count =", len(primes))


#If the prime count is even, find the sum of the middle two primes.If it is odd, print the single middle prime.
count = len(primes)

if count == 0:
    print("No primes in this range")
elif count%2 == 0:
    mid = count//2
    print("Sum of middle two =", primes[mid-1]+primes[mid])
else:
    print("Middle prime =", primes[count//2])


#Find the sum of all prime numbers from 1 to 100.
total = 0
for n in range(2,101):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        total += n
print("Sum of primes =", total)


#Take the number of terms from the user and print the Fibonacci series, starting with a=-1, b=1.
n = int(input("Number of terms:"))
a = -1
b = 1

for i in range(n):
    print(a, end="")
    c=a+b
    a=b
    b=c


#Write a program to print the 5th to 12th terms of the Fibonacci series.
a = -1
b = 1

for term in range(1,13):
    if term>=5:
        print("Term", term,"=",a)
    c=a+b
    a=b
    b=c


#Take 2 numbers from the user and print the result of Arithmetic, Comparison and Bitwise operators.
a = int(input("First number:"))
b = int(input("Second number:"))

print("---Arithmetic---")
print("a+b =", a+b)
print("a-b =", a-b)
print("a*b =", a*b)
print("a**b =", a**b)
if b!=0:
    print("a/b =", a/b)
    print("a//b =", a//b)
    print("a%b =", a%b)
else:
    print("Division by zero not possible")

print("---Comparison---")
print("a==b:",a==b)
print("a!=b:",a!=b)
print("a>b:",a>b)
print("a<b:",a<b)
print("a>=b:",a>=b)
print("a<=b:",a<=b)

print("---Bitwise---")
print("a&b =", a&b)
print("a|b =", a|b)
print("a^b =", a^b)
print("~a =", ~a)
print("a<<1 =", a<<1)
print("a>>1 =", a>>1)


#Create a list and write examples of in, nor in, == and is.
nums = [10,20,30,40]

print(20 in nums)
print(50 in nums)
print(50 not in nums)

same = nums
other = [10,20,30,40]

print(nums == other)
print(nums is other)
print(nums is same)





















































