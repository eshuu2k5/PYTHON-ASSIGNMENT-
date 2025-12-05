N = int(input("Enter no. of partner:"))
x = int(input("Enter minimum skill required to be a partner:"))
for i in range(1,N+1):
    m = int(input("Enter the skill level of partner:"))
    if x>=m :
        print("No")
    else:
        print("Yes")