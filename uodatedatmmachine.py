current_balance = 25000
pin = "1234"

entered_pin = input("Enter PIN: ")

if entered_pin != pin:
    print("Wrong PIN!")

else:

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Select Option: ")

        if choice == "1":

            print(f"Current Balance : {current_balance}")

        elif choice == "2":

            amount = int(input("Deposit Amount: "))

            current_balance += amount

            print(f"{amount} taka deposited successfully")
            print(f"New Balance : {current_balance}")

        elif choice == "3":

            amount = int(input("Withdraw Amount: "))

            if amount > current_balance:

                print("Insufficient Balance")

            elif amount % 500 != 0:

                print("Only 500 or 1000 multiple allowed")

            else:

                current_balance -= amount

                note1000 = amount // 1000
                remain = amount % 1000
                note500 = remain // 500

                print(f"{amount} taka withdrawn successfully")
                print(f"1000 TK Note : {note1000}")
                print(f"500 TK Note : {note500}")
                print(f"Remaining Balance : {current_balance}")

        elif choice == "4":

            print("ATM babohar korar jonno dhonnobad")
            break

        else:

            print("Invalid Option")