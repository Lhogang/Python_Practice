class Account:
    def __init__(self, balan, acc):
        self.balance = balan
        self.account_num = acc
        
    def debit(self, amount):
        self.balance -= amount
        print(amount, "has been debited.")
        print("Total balance is: ", self.get_balance())
        
    def credit(self, amount):
        self.balance += amount
        print(amount, "has been credited")
        print("Total balance is: ", self.get_balance())
    
    def get_balance(self):
        return self.balance
        

acc1 = Account(10000, 1234)
acc1.debit(5000)
acc1.credit(50000)

        