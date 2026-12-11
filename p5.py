                   #PYTHON ASSIGNMENT NO. 5

#Print the numbers from 1 to 100 using a while loop.
i = 1
while i<=10:
    print(i)
    i+=1


#Print the numbers from 10 to 1 using a while loop.
i = 10
while i>=1:
    print(i)
    i-=1


#Print all even numbers from 2 to 20.
i = 2
while i<=20:
    print(i)
    i+=2


#Print all odd numbers from 1 to 19.
i = 1
while i<=19:
    print(i)
    i+=2


#Display the multiplication table of 5 using while.
i = 1
while i<=10:
    print("5 x", i,"=", 5*i)
    i+=1


#Find the sum of numbers from 1 to 10 using while.
i = 1
total = 0
while i<= 10:
    total=total+i
    i+=1
    print("Sum =", total)


#Check whether 13 is prime using class program.
n = 13

if n > 1:
    for i in range(2, n):
        if n%i==0:
            print(n,"is not prime")
            break
    else:
        print(n,"is prime")
else:
    print(n,"is not prime")



#Check whether 25 is prime using the class program.
n = 25

if n > 1:
    for i in range(2, n):
        if n%i==0:
            print(n,"is not prime")
            break
    else:
        print(n,"is prime")
else:
    print(n,"is not prime")


#Modify the assignment to print prime numbers from 1 to 50.
for n in range(2, 51):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        print(n)


#Count how many prime numbers exist from 1 to 100.
count = 0
for n in range(2,101):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        count +=1
print("Total primes =", count)



















