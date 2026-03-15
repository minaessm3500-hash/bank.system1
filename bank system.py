class BankAccount:
    
    def init(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposit successful")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance")
        else:
            self.balance -= amount
            print("Withdraw successful")

    def check_balance(self):
        print("Balance:", self.balance)


account1 = BankAccount("Mina", 1000)

account1.deposit(500)
account1.withdraw(200)
account1.check_balance()