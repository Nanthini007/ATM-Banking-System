amt_balance = 5000
correct_pin = 2026
current_attempts = 0
total_attempts = 3

while current_attempts < total_attempts:

    pin = int(input("Enter a PIN: "))

    if pin == correct_pin:
        print("Login successfully")

        while True:
            print("\n--- MENU ---")
            print("1. Check balance")
            print("2. Deposit money")
            print("3. Withdraw money")
            print("4. Exit")

            option = int(input("Enter an option: "))

            if option == 1:
                print("Balance amount:", amt_balance)

            elif option == 2:
                dept = float(input("Enter deposit amount: "))

                if dept > 0:
                    amt_balance += dept
                    print("Current balance:", amt_balance)
                else:
                    print("Invalid amount")

            elif option == 3:
                withdraw = float(input("Enter withdrawal amount: "))

                if withdraw > amt_balance:
                    print("Insufficient balance")

                elif withdraw <= 0:
                    print("Invalid amount")

                else:
                    amt_balance -= withdraw
                    print("Please collect your cash")
                    print("Current balance:", amt_balance)

            elif option == 4:
                print("Thank you for using the ATM")
                break

            else:
                print("Invalid option")

        break

    else:
        current_attempts += 1

        remaining = total_attempts - current_attempts

        if remaining > 0:
            print("Invalid PIN, try again")
            print("Attempts remaining:", remaining)
        else:
            print("Account blocked")
