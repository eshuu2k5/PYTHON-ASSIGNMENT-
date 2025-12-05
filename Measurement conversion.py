print("Enter conversion unit : ")
print("1. Foot")
print("2. Yard")
print("3. Centimeter")
print("4. Meter")
unit = int(input("Enter choice (Enter index no.): "))
inch = float(input("Enter inches to be converted : "))
if unit == 1 :
    print("{} inches in Foot : ".format(inch),round(inch/12,2))
elif unit == 2 :     
    print("{} inches in Yard : ".format(inch),round(inch/36,2))
elif unit == 3 :
    print("{} inches in Centimeters : ".format(inch),round(inch/2.54,2))    
elif unit == 4 : 
    print("{} inches in Meters : ".format(inch),round(inch/39.37,2))       