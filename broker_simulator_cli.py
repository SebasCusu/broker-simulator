class User:
    """Represents a brokerage user with a cash balance and owned shares."""

    def __init__(self, balance: float = 0, shares: float = 0):
        # Store the user's current cash balance and number of shares
        self.balance = balance
        self.shares = shares

    def deposit(self, deposit_amount) -> bool:
        """Add cash to the user's balance. Returns True on success."""
        # Reject zero or negative deposits
        if deposit_amount <= 0:
            print("\nInvalid amount")
            return False

        # Increase the balance and confirm the deposit
        self.balance += deposit_amount
        print(f"\nSuccessfully deposited: ${deposit_amount:.2f}")
        return True

    def buy_shares(self, price, buy_quantity) -> bool:
        """Buy a given quantity of shares at the given price."""
        # Total cost of the purchase
        total_cost = price * buy_quantity

        # Reject zero or negative quantities
        if buy_quantity <= 0:
            print("\nInvalid purchase quantity")
            return False

        # Check that the user has enough cash for the purchase
        if total_cost > self.balance:
            print("\nInsufficient funds")
            return False

        # Apply the transaction: deduct cash and add shares
        self.balance -= total_cost
        self.shares += buy_quantity
        print(f"\nSuccessfully bought {buy_quantity}")
        return True

    def sell_shares(self, price, sell_quantity):
        """Sell a given quantity of shares at the given price."""
        # Total value of the sale
        total_cost = price * sell_quantity

        # Reject zero or negative quantities
        if sell_quantity <= 0:
            print("Invalid sale quantity")
            return False

        # Check that the user owns enough shares to sell
        if sell_quantity > self.shares:
            print("Insufficient shares")
            return False

        # Apply the transaction: add cash and remove shares
        self.balance += total_cost
        self.shares -= sell_quantity
        print(f"Successfully sold {sell_quantity} shares")
        return True


def display_menu():
    """Print the available CLI menu options."""
    print("\n1: Deposit Cash")
    print("2: Buy Shares")
    print("3: Sell Shares")
    print("4: View Portfolio Data")
    print("5: Exit")
