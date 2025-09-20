# Ask the user for the number of rows
rows = int(input("Enter the number of rows: "))

# Outer loop for the number of rows
for i in range(1, rows + 1):
    # Inner loop to print spaces
    # The number of spaces decreases with each row
    for j in range(rows - i):
        print(" ", end="")

    # Inner loop to print stars
    # The number of stars increases with each row
    for k in range(i):
        print("*", end="")

    # Move to the next line after each row is complete
    print()
