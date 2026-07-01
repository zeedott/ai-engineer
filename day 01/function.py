# function - a block of code that performs a specific task
def greet(name):
    print(f"Hello, {name}!")


greet("Arif")  # Call the function with an argument

# function with return value
f_number = int(input("Enter the first number: "))
s_number = int(input("Enter the second number: "))
operator = input("Enter the operator (+, -, *, /): ")


def calculator(f_number, s_number, operator):
    if operator == "+":
        return f_number + s_number
    elif operator == "-":
        return f_number - s_number
    elif operator == "*":
        return f_number * s_number
    elif operator == "/":
        if s_number != 0:
            return f_number / s_number
        else:
            return "undefined (cannot divide by zero)"
    else:
        return "Invalid operator"


result = calculator(
    f_number, s_number, operator
)  # Call the calculator function with arguments
print(f"Result: {result}")  # Print the result


# function to check if a number is prime
n = int(input("Enter a number: "))
def prime_number(n):

    if n <= 1:
        print("Not Prime")
    else:
        is_prime = True

        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                is_prime = False
                break

        if is_prime:
            print("Prime")
        else:
            print("Not Prime")

prime_number(n)  # Call the prime_number function with an argument

# function to check if a number is even or odd
def even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"
even_odd_result = even_odd(n)  # Call the even_odd function with an argument
print(f"The number {n} is {even_odd_result}.")  # Print the result