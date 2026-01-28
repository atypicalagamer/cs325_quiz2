# Michael Tomlin
# Calculator Program
# 1/28/26

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

if __name__ == "__main__":
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    
    choice = input("Enter choice (1 or 2): ")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"Result: {add(num1, num2)}")
    elif choice == '2':
        print(f"Result: {subtract(num1, num2)}")