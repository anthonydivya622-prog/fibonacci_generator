print("=" * 45)
print("       FIBONACCI SERIES GENERATOR")
print("=" * 45)

n = int(input("Enter the number of terms: "))

a = 0
b = 1

print("\nFibonacci Series:")

if n <= 0:
    print("Please enter a positive number.")

else:
    for i in range(n):
        print(a, end=" ")

        # Calculate next number
        next_number = a + b
        a = b
        b = next_number

print("\n" + "=" * 45)