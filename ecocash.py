# EcoCash *143# USSD Simulation (Final Version)

print("Dial *143# to access EcoCash")
dial = input("Enter code: ")

if dial == "*143#":
    balance = 3  # change this to test different cases

    while True:
        print("\n--- EcoCash Menu ---")
        print("1. Buy Bundles")
        print("2. Check Balance")
        print("3. Exit")

        option = input("Select option: ")

        if option == "1":
            print("\n--- Bundles ---")
            print("1. WhatsApp Bundle - $1")
            print("2. Daily Bundle - $2")
            print("3. Weekly Bundle - $5")

            bundle_choice = input("Choose bundle: ")

            if bundle_choice == "1":
                price = 1
                bundle = "WhatsApp Bundle"
            elif bundle_choice == "2":
                price = 2
                bundle = "Daily Bundle"
            elif bundle_choice == "3":
                price = 5
                bundle = "Weekly Bundle"
            else:
                print("Invalid choice")
                continue

            print(f"\nYou selected {bundle} (${price})")
            print("1. Yes (Confirm Purchase)")
            print("2. No (Do Not Purchase)")

            confirm = input("Select option: ")

            if confirm == "1":
                if balance >= price:
                    balance -= price
                    print(f"\n Thank you for purchasing {bundle}.")
                    print("Redirecting to your bundle service...")
                    break
                else:
                    print("\n Sorry, you have insufficient funds.")
                    print("Try again next time.")
                    break

            elif confirm == "2":
                print("\n You chose not to complete the purchase.")
                print("Thank you for using EcoCash.")
                break

            else:
                print("Invalid option")

        elif option == "2":
            print(f"\n Your balance is: ${balance}")

        elif option == "3":
            print("Thank you for using EcoCash")
            break

        else:
            print("Invalid option")

else:
    print("Invalid USSD code")