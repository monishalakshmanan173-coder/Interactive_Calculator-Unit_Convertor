def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

def km_to_miles(km):
    return km * 0.621371

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def kg_to_pounds(kg):
    return kg * 2.20462


while True:
    print("\n================================")
    print("     INTERACTIVE CALCULATOR")
    print("================================")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Unit Conversion")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "6":
        print("Thank you for using Calculator!")
        break

    elif choice in ["1", "2", "3", "4"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                print("Result:", addition(num1, num2))

            elif choice == "2":
                print("Result:", subtraction(num1, num2))

            elif choice == "3":
                print("Result:", multiplication(num1, num2))

            elif choice == "4":
                if num2 == 0:
                    print("Error: Cannot divide by zero!")
                else:
                    print("Result:", division(num1, num2))

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    elif choice == "5":
    	print("\n--- UNIT CONVERSION ---")
    	print("1. KM to Miles")
    	print("2. Celsius to Fahrenheit")
    	print("3. KG to Pounds")

    	conversion_choice = input("Choose conversion (1-3): ")

    	try:
        	if conversion_choice == "1":
            		km = float(input("Enter kilometers: "))
            		print("Miles:", km_to_miles(km))

        	elif conversion_choice == "2":
            		celsius = float(input("Enter Celsius: "))
            		print("Fahrenheit:", celsius_to_fahrenheit(celsius))

        	elif conversion_choice == "3":
            		kg = float(input("Enter kilograms: "))
            		print("Pounds:", kg_to_pounds(kg))

        	else:
            		print("Invalid conversion choice!")

    	except ValueError:
        	print("Invalid input! Please enter numbers only.")

    	else:
        	print("Invalid choice! Please select 1-6.")