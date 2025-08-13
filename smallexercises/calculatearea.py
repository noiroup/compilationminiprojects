def calculate_area(length, width):
    area = length * width
    return area

length = int(input("Enter a number: "))
width = int(input("Enter a number: "))

area= calculate_area(length, width)

print("Area:", area)