N = int(input("Enter number of testcases : "))
for k in range(1,N+1):
    print("Testcase ",k,":")
    num1 = int(input("Enter 1st number : "))
    num2 = int(input("Enter 2nd number : "))
    for i in range(1,num1*num2+1,1) : 
        if i%num1 == 0 and i%num2 == 0 :
            print("LCM : ",i)
            break
    for j in range(1,num1+1):
        if num1%j == 0 and num2%j == 0 :
            gcd = j
    print("GCD : ",gcd)