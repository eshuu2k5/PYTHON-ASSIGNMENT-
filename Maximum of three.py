num1 = int(input("Enter 1st number : "))
num2 = int(input("Enter 2nd number : "))
num3 = int(input("Enter 3rd number : "))
maximum = num1 if num1 >= num2 else num2
maximum = maximum if maximum >= num3 else num3
print(f"The maximum of {num1}, {num2}, and {num3} is: {maximum}")