class Bank:
    balance = 0
    def __init__(self,CusNAme,balance):
        self.CusNAme = CusNAme
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        print("Great, Your current balance is ", self.balance, "operation done in:", datetime.datetime.now())
    def withdraw(self,amount):
        if amount > self.balance:
            raise Exception("you do not have enough money")
        self.balance -= amount
        print("Your current balance is ", self.balance, "operation done in:" ,datetime.datetime.now())
    def display_balance(self):
            print("Customer name is: " ,self.CusNAme,"His balance is: ",self.balance)
class SavingsAccount(Bank):
    interest_rate = 0
    def __init__(self,CusNAme,balance):
        super().__init__(CusNAme,balance)
    def add_interest(self):
        balance = self.balance

        interest = int (input("Enter your interest rate in percent: "))
        if interest == '':
            interest = 0
        else :
            interest = interest / 100
            self.balance = self.balance + (balance * interest)
        print("Your current balance after interest is ", self.balance, "operation done in:" ,datetime.datetime.now())
class CheckingAccount(Bank):
    overdraft_limit = 500
    def __init__(self,CusNAme,balance,overdraft_limit=500):
        super().__init__(CusNAme,balance)
        self.overdraft_limit = overdraft_limit
    def withdraw(self,amount):
        if amount > self.balance:
            overdraft_limit = self.overdraft_limit - amount
            print("You withdrawed money from your overdraft limit, You now owe us", (500 - overdraft_limit), "operation done in:" ,datetime.datetime.now())
T1 = SavingsAccount(CusNAme= 'Mohamed', balance=1000)
T1.add_interest()
T1.deposit(5000)
T1.withdraw(5800)
T1.display_balance()