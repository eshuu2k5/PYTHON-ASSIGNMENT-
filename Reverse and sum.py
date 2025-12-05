N = int(input("Enter number of testcases : "))
for i in range(1,N+1) : 
    sum1 = 0
    sum2 = 0
    print("Testcase ",i)
    num1 = int(input("Enter first number : "))
    num2 = int(input("Enter second number : "))
    while num1>0 :
        x = num1 % 10
        sum1 = sum1 * 10 + x
        num1 = num1 // 10
    while num2>0 :
        y = num2 % 10
        sum2 = sum2 * 10 + y
        num2 = num2 // 10
    print("Sum : ",sum1 + sum2)    