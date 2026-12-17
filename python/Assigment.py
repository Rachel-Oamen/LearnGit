#square and cube root
"""
for number in range (0,6):
    square = number ** 2
    cube = number ** 3
    print(number, "\t", square, "\t", cube) 
    
   # Arithmetic operation
numbers = 0;
for count in range(3):
        number = int(input("Enter an integer numbers: "))
        
Total = total + numbers
average = total / 3
product = product * numbers
smallest = min(numbers)
largest = max(numbers)

print("Sum:", total)
print("Average:", average)
print("Product:", product)
print("Smallest:", smallest)
print("Largest:", largest)

#convert from decimal to binary
number= int(input("Enter a Binary Number: "))
decimal=0;
position=1;
while number >0:
    digit = number % 10
    decimal = decimal + (digit + position)
    number = number // 10
    position = position * 2
print("Decimal Equivalent is:", decimal)

#Factoria
factoria = 1
number = int(input("Enter a number: "))
for count in range(1, number, + 1):
    factoria = factoria * count
print(factoria)"""


#palidrom
number = int(input("Enter number of your choice to check"))
newnumber = number
reverse = 0
while number % 10
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
if newnumber == reverse:
    print("palidrom")
else:
    print("is not a palidrom")
