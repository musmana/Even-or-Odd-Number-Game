# Even or Odd Number Game
# Using Operators & Conditional Statements

print("=" * 40)
print("      EVEN OR ODD NUMBER GAME")
print("=" * 40)

# Get number from user
number = int(input("Enter a number: "))

# Check if number is even or odd using modulus operator
if number % 2 == 0:
    print(f"\n🎉 The number {number} is EVEN!")
else:
    print(f"\n🔢 The number {number} is ODD!")

# Additional information
print(f"\n--- Number Analysis ---")
print(f"Number entered: {number}")
print(f"Remainder when divided by 2: {number % 2}")