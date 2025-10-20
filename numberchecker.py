
print("=== Even or Odd Checker ===")

while True:
    try:
        num = int(input("\nEnter a number: "))

        if num % 2 == 0:
            print(f"{num} is Even ✅")
        else:
            print(f"{num} is Odd 🔹")

        choice = input("Do you want to check another number? (y/n): ").lower()
        if choice != 'y':
            print("Exiting... 👋 Goodbye!")
            break

    except ValueError:
        print("⚠️ Please enter a valid number!");

