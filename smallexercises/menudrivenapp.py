def find_factors(number):
    print(f"Factors of {number}:")
    for i in range(1, number + 1):
        if number % i == 0:
            print(i, end=' ')
    print()

def is_prime(number):
    if number < 2:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True

def reverse_number(number):
    reversed_num = 0
    while number > 0:
        digit = number % 10
        reversed_num = reversed_num * 10 + digit
        number //= 10
    return reversed_num

def sum_of_digits(number):
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total

def is_palindrome(number):
    return number == reverse_number(number)

# Menu Loop
while True:
    print("\n--- MENU ---")
    print("1. Find all factors")
    print("2. Check if prime")
    print("3. Reverse the number")
    print("4. Sum of digits")
    print("5. Check if palindrome")
    print("6. Exit")

    choice = input("Enter your choice (1–6): ")

    if choice == '6':
        print("Exiting... Goodbye!")
        break

    if choice in ['1', '2', '3', '4', '5']:
        num = int(input("Enter a number: "))

        if choice == '1':
            find_factors(num)
        elif choice == '2':
            if is_prime(num):
                print(f"{num} is a prime number.")
            else:
                print(f"{num} is not a prime number.")
        elif choice == '3':
            print("Reversed number:", reverse_number(num))
        elif choice == '4':
            print("Sum of digits:", sum_of_digits(num))
        elif choice == '5':
            if is_palindrome(num):
                print(f"{num} is a palindrome.")
            else:
                print(f"{num} is not a palindrome.")
    else:
        print("Invalid choice. Please try again.")
