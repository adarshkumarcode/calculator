#function to display the calculator menu
def display_menu():
    print("Welcome to the Calculator!")
    print("Please select an option (1-5):")
    print("1 . Add")
    print("2 . Subtract ")
    print("3 . Multiply")
    print("4 . Divide")
    print("5 . Exit")

# for add
def add(x, y):
    return x + y
# for subtract
def sub(x, y):
    return x - y
# for multiply
def mul(x, y):
    return x * y
# for divide
def div(x, y):
    if y != 0:
        return x / y
    else:
        return "Error: division by zero is not allowed"

def calculator():
    while True:
        display_menu()

        # take user input
        choice = input("Enter your choice (1-5): ")
        if choice == '5':
            print("Exit")
            break
        # check if choice is available 
        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input, please enter numbers.")
                continue

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"{num1} - {num2} = {sub(num1, num2)}")
            elif choice == '3':
                print(f"{num1} * {num2} = {mul(num1, num2)}")
            elif choice == '4':
                result = div(num1, num2)
                print(f"{num1} / {num2} = {result}")
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    calculator()