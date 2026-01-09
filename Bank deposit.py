def bank():
    balance = 1000

    x = input("Your balance is 1000.\nDo you want to deposit or withdraw? (or type exit): ").lower()

    while x != "exit":
        if x == "deposit":
            amount = int(input("How much do you want to deposit? "))
            balance += amount
            print("New balance:", balance)

        elif x == "withdraw":
            amount = int(input("How much do you want to withdraw? "))
            balance -= amount
            print("New balance:", balance)

        else:
            print("Invalid option!")

        # Ask again
        x = input("\nDo you want to deposit, withdraw, or exit? ").lower

    print("Goodbye! Final balance:", balance)

bank()