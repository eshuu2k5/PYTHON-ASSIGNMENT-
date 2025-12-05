N = int(input("Enter no. of testcases:"))
for i in range(1,N+1) :
    l = 1
    r = 1
    a = int(input("Enter base : "))
    b = int(input("Enter index : "))
    while l <= b :
        r *= a
        l += 1
    print(r%10)
         