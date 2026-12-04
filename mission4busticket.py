# পাইথন মিশন ৮: বাস টিকিট কাউন্টার
# এটি starter file. Mission rule অনুযায়ী মূল logic নিজে লিখুন.
# TODO অংশগুলো পূরণ করলে project সম্পূর্ণ হবে.

TOTAL_SEATS = 40
TICKET_PRICE = 800
STUDENT_DISCOUNT = 0.20
CHILD_DISCOUNT = 0.50
GROUP_MIN_TICKETS = 5
GROUP_DISCOUNT = 100

sold_tickets = 0
total_income = 0
remaining_seats = TOTAL_SEATS


def show_menu():
    print("\n--- বাস টিকিট কাউন্টার ---")
    print("রুট: ঢাকা → চট্টগ্রাম")
    print("1. টিকিট কাটুন")
    print("2. বাকি সিট দেখুন")
    print("3. আজকের হিসাব")
    print("4. কাউন্টার বন্ধ করুন")


def show_remaining_seats():
    print(f"বাকি সিট: {remaining_seats}")


def show_report():
    print(f"মোট বিক্রি: {sold_tickets}টা টিকিট")
    print(f"মোট আয়: ৳{total_income}")


def buy_ticket():
    global sold_tickets, total_income, remaining_seats

    # TODO 1: টিকিটের সংখ্যা input নিন.
    # Bonus hint: int করার আগে .isdigit() দিয়ে check করুন, যাতে "abc" বা "-2" দিলে crash না করে.

    # TODO 2: সংখ্যাটা বাকি সিটের চেয়ে বেশি হলে লিখুন: দুঃখিত, মাত্র X টা সিট বাকি

    # TODO 3: যাত্রীর ধরন input নিন: সাধারণ / ছাত্র / শিশু

    # TODO 4: ছাড়ের হার ঠিক করুন.
    # সাধারণ = 0, ছাত্র = 20%, শিশু = 50%

    # TODO 5: মোট দাম হিসাব করুন.
    # 5 বা তার বেশি টিকিট হলে মোট দাম থেকে আরো ৳100 ছাড় দিন.

    # TODO 6: sold_tickets, total_income, remaining_seats update করুন.

    # TODO 7: রসিদ দেখান: টিকিট সংখ্যা, ধরন, মোট দাম.

    # TODO 8: সব সিট শেষ হলে লিখুন: হাউসফুল!

    print("TODO: এখানে টিকিট কাটার logic লিখুন")


while True:
    show_menu()
    choice = input("অপশন দিন: ").strip()

    if choice == "1":
        buy_ticket()
    elif choice == "2":
        show_remaining_seats()
    elif choice == "3":
        show_report()
    elif choice == "4":
        print("\n--- শেষ হিসাব ---")
        show_report()
        print("কাউন্টার বন্ধ করা হলো")
        break
    else:
        print("সঠিক অপশন দিন")
