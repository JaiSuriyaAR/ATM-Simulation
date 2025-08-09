class Acc:
    def __init__(self, pin, balance):
        self.pin = pin
        self.balance = balance
    def get_pin(self):
        return self.pin
    def get_balance(self):
        return self.balance
    def set_balance(self, new_balance):
        self.balance = new_balance
class ATM(Acc):
    def __init__(self, pin, balance):
        super().__init__(pin, balance)
    def atm_operation(self):
        user_pin = int(input("Enter the PIN number :"))
        if user_pin != self.get_pin():
            print("Invalid PIN")
            return
            
        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Withdraw")
            print("3. Deposit")
            print("4. Exit")
            choice = input("Select Option :")
            if choice == "1":
                print(f"Your Current balance is :₹{self.get_balance()}")
            elif choice == "2":
                amount = int(input("Enter the Withdrawal amount :"))
                if 0 < amount <= self.get_balance():
                    self.set_balance(self.get_balance() - amount)
                    print(f"Withdrawal amount: ₹{amount} Current balance: ₹{self.get_balance()}")
                else:
                    print("Insufficient funds")
            elif choice == "3":
                amount = int(input("Enter amount to deposit : ₹"))
                if amount > 0:
                    self.set_balance(self.get_balance() + amount)
                    print(f"₹{amount} deposited. New balance: ₹{self.get_balance()}")
                else:
                    print("Invalid amount")
            elif choice == "4":
                print("Thank you for banking with us!")
                break
            else:
                print("Invalid Option")
atm = ATM(pin=1234, balance=15000)
atm.atm_operation()