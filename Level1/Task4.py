def calculator():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+,-,*,/,%): ")
            num2 = float(input("Enter second number: "))
            
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Error: Division by zero!")
                    continue
                result = num1/num2
            elif operator == '%':
                if num2 == 0:
                    print("Error: Modulo by zero!")
                    continue
                result = num1%num2
            else:
                print("Invalid operator choosen")
                continue
            print(f"Result: {result}")
            
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            
        choice = input("Do you wish to continue with system? (yes/y,no/n)")
        if choice not in ['yes','y']:
            print("Goodbye!")
            break
        
calculator()