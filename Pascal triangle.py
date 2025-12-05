rows = int(input("Enter number of rows: "))
coef = 1
for i in range(0,rows):
    for j in range(0,i+1):
        if i==0 or j==0 :
            coef = 1
        else :
            coef = coef * (i-j+1)//j
        print(coef,end=" ")        
    print()
