# ATM Machine Project

money = 10000
account_balance = money
current_balance = account_balance

while True:

    print("\n===== ATM MACHINE =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("apnar options select korun: ")

    if choice == "1":

        print(f"\n present jomma: {current_balance} টাকা")

    elif choice == "2":

        amount = float(input("jomma korar porimun likun: "))

        current_balance = current_balance + amount

        print(f"{amount} taka successfully jomma haiche ।")
        print(f"notun balance : {current_balance} taka")

    elif choice == "3":

        amount = float(input("withdraw korar porimun likun: "))

        if amount <= current_balance:

            current_balance = current_balance - amount

            print(f"{amount} taka successfully withdraaw haiche।")
            print(f"bakhi balance : {current_balance} taka")

        else:

            print("dukkito। prosthapito porimun apanar balnce nei.")

    elif choice == "4":

        print("ATM babohar korar jhonno dhannobadh।")
        break

    else:

        print("vull options! abar try korun")