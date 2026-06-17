name = input("Enter your name: ")
print("Welcome Mr.", name )
print("to the Calculator")



def add(a, b ):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if (b == 0):
        return("num cannot be divided by zero")
    else:
        return a / b    

while True:
    print("\n--- calculator ---")
    print("1. add")
    print("2. subtract")
    print("3. multiply")
    print("4. divide")    
    print("5. exit")

    choice = input("enter choise (1-5):")

    if choice == "5":
        print("Goodbye!")
        break

    num1 = float(input("enter first number: "))
    num2 = float(input("enter second number: "))

    if choice == "1":
        print("Result:", add(num1, num2))

    elif choice == "2":
        print("Result:", subtract(num1, num2))

    elif choice == "3":
        print("Result:", multiply(num1, num2))

    elif choice == "4":
        print("Result:", divide(num1, num2))

    else:
        print("Invalid Choice")

        