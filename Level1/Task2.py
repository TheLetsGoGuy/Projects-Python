def celsius_to_fahrenhiet(c):
    return (c*(9/5))+32

def fahrenhiet_to_celsius(f):
    return (f-32)*(5/9)

while True:
    print("Temperature Conversion options")
    print("Option 1:Celsius to Fahrenhiet")
    print("Option 2:Fahrenhiet to Celsius")
    print("Option 3:Exit")
    
    option = int(input("Enter your option:\n"))

    if option == 1:
        c = float(input("Enter temperature in Celsius:"))
        f = celsius_to_fahrenhiet(c)
        print("Fahrenhiet = ",f)
        
    elif option == 2:
        f = float(input("Enter temperature in Fahrenhiet:"))
        c = fahrenhiet_to_celsius(f)
        print("Celsius = ",c)
        
    elif option == 3:
        print("Thank You for using the system.")
        break
        
    else:
        print("Wrong Option opted. Please select between the options given above.")