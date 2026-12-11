                  #PYTHON ASSIGNMENT NO. 4

#Print all characters of your name, one character per line.
name = "Rajveer"
for ch in name:
    print(ch)


#Print numbers from 1 to 20 using range().
for i in range(1, 21):
    print(i)


#Print odd numbers from 1 to 19.
for i in range(1,20,2):
    print(i)


#Print numbers from 10 down to 1.
for i in range(10,0,-1):
    print(i)


#Print "Grow with Me" exactly 5 times.
for i in range(5):
    print("Grow with Me")


#Find the sum of integers from 1 to 10 using a for loop.
total = 0
for i in range(1, 11):
    total = total + i
print("Sum=", total)


#Print the multiplication table of 7, from 7x1 to 7x10.
for i in range(1,11):
    print("7 x", i, "=", 7*i)


#Predict the output of range(2,10,3).
print(list(range(2,10,3)))


#Modify the ATM code so it allows 5 PIN attempts instead of 3.
correct_pin = 1234

for attempt in range(5):
    pin = int(input("Enter PIN:"))
    if pin == correct_pin:
        print("PIN correct")
        break
    else:
        print("Wrong PIN")
else:
    print("Card Blocked")


#Add a check that withdrawal amount must be greater than zero.
correct_pin = 1234

for attempt in range(5):
    pin = int(input("Enter PIN:"))
    if pin == correct_pin:
        amount = int(input("Enter withdrawal amount:"))
        if amount>0:
            print("Please collect",amount)
        else:
            print("Amount must be greater than zero")
        break
    else:
        print("Wrong PIN")
else:
    print("Card Blocked")









