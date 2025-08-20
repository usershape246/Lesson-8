# Activity 1:
num = int(input("Enter a number for the amount of whole numbers to add: "))
sum = 0
for i in range(1, num+1):
    sum = i + sum
print("The total sum of",num,"whole numbers is",sum)

# Activity 2:
str = input("Please enter a string: ")
str2 = ("")

for i in str:
    str2 = i + str2
    print(str2)
print("The original string:",str)
print("The reversed string:",str2)

# Activity 3:
num = int(input("Enter a number "))
for i in range(num, 0, -1):
    print(i)