
print("===== WELCOME TO PYTHON ATM =====")

balance = 5000

print("\n1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Exit")

choice = int(input("\nEnter your choice: "))

if choice == 1:
    print("Your current balance is:", balance)

elif choice == 2:
    amount = int(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount
        print("Money deposited successfully!")
        print("New balance:", balance)
    else:
        print("Invalid deposit amount!")

elif choice == 3:
    amount = int(input("Enter withdrawal amount: "))

    if amount > 0:
        if amount <= balance:
            balance = balance - amount
            print("Please collect your cash!")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance!")
    else:
        print("Invalid withdrawal amount!")

elif choice == 4:
    print("Thank you for using Python ATM!")

else:
    print("Invalid choice! Please select 1 to 4.")
