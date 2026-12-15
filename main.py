from broker_sim_cli import User
from broker_sim_cli import display_menu


def main():
    """Run the interactive broker CLI menu loop."""
    # Start with an empty portfolio
    user = User(balance=0.0, shares=0)

    # Keep showing the menu until the user chooses to exit
    while True:
        display_menu()
        # Read and normalize the user's menu choice
        option = input("\nSelect an option: ").strip()

        if option == "1":
            # Deposit cash: validate numeric input first
            try:
                amount = float(input("Enter deposit amount: $"))
            except ValueError:
                print("\nInvalid amount")
                continue
            user.deposit(amount)

        elif option == "2":
            # Buy shares: validate price and quantity input
            try:
                price = float(input("Enter share price: $"))
                quantity = int(input("Enter quantity to buy: "))
            except ValueError:
                print("\nInvalid input")
                continue
            user.buy_shares(price, quantity)

        elif option == "3":
            # Sell shares: validate price and quantity input
            try:
                price = float(input("Enter share price: $"))
                quantity = int(input("Enter quantity to sell: "))
            except ValueError:
                print("\nInvalid input")
                continue
            user.sell_shares(price, quantity)

        elif option == "4":
            # Display the current portfolio summary
            print("\n--- Portfolio ---")
            print(f"Balance: ${user.balance:.2f}")
            print(f"Shares: {user.shares}")

        elif option == "5":
            # Exit the menu loop
            print("\nGoodbye!")
            break

        else:
            # Handle unrecognized menu options
            print("\nInvalid option")


if __name__ == "__main__":
    # Entry point when the script is run directly
    main()
