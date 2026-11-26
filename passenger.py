class PassengerAccount:
    def __init__(self,name):
        self.name = name
        self.__WalletBalance = 0
        #make wallet balance private and set to 0

    def top_up_wallet(self, amount):
        #Add validation, if amount <0 raise a value errror otherwise add
        if amount < 0:
            raise ValueError("Amount to top up must be more than $0.")
        self.__WalletBalance += amount

    def pay_for_ride(self, fare_amount):
        if self.__WalletBalance < fare_amount:
            raise ValueError("Insufficient funds! Please top up.")
        self.__WalletBalance -= fare_amount
        print(f"Ride paid. Remaining balance: ${self.__WalletBalance:.2f}")

    def check_balance(self):
        return self.__WalletBalance

h = PassengerAccount("John Doe")
h.top_up_wallet(-300)
