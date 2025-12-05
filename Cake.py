T = int(input("Enter no. of testcases : "))
for i in range(1,T+1):
    print("Testcase {}".format(i))
    N = int(input("Enter number of lemon cakes :  "))
    print("Packet size : ",N // 2 + 1)