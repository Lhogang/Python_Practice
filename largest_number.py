first_number = input("Enter the first number:")
second_number = input("Enter the second number")
third_number = input("Enter the third number:")

if first_number > second_number and first_number > third_number :
    print("The largest number is :", first_number)

elif second_number > first_number and second_number > third_number :
    print ("the largest number is :", second_number)

else :
    print ("The largest number is: ", third_number)
