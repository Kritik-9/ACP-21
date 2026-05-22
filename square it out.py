start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))
squares = []
even_squares = []
odd_squares = []
for i in range(start, end + 1):
    square_value = i ** 2
    squares.append(square_value)
for num in squares:
    if num % 2 == 0:
        even_squares.append(num)
    else:
        odd_squares.append(num)
print("All squares in range:", squares)
print("Even squares:", even_squares)
print("Odd squares:", odd_squares)