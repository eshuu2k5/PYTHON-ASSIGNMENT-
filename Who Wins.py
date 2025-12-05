N = int(input("Enter number of stones : "))
used = 0
i = 1
while True :
    if used+i>=N:
        print("Ramesh")
        break
    used+=i
    if used+2*i>=N:
        print("Suresh")
        break
    used+=2*i
    i+=1   