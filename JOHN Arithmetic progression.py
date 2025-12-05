a = int(input("Enter first term : "))
d = int(input("Enter difference : "))
n = int(input("Enter number of terms : "))
_sum = 0
print("AP : ")
for i in range(0,n) : 
    print(a+i*d," ")
    _sum += a+i*d
print ("Sum of {} terms : ".format(n),_sum)      