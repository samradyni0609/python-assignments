class BankAccount:
    ROI = 10.5   

    def __init__(self,Name,Amount):
        self.Name= Name
        self.Amount= Amount
    def Display(self):
        print("Account Holder:",self.Name)
        print("Balance:",self.Amount)
    def Deposit(self):
        money = float(input("Enter deposit amount:"))
        self.Amount += money
    def Withdraw(self):
        money = float(input("Enter withdrawal amount:"))
        if money <= self.Amount:
            
            self.Amount -= money
        else:
            print("Insufficient balance")

    def CalculateInterest(self):
        interest = (self.Amount*BankAccount.ROI)/100
        return interest


Obj1 = BankAccount("Samradyni",5000)


Obj1.Deposit()
Obj1.Withdraw()
Obj1.Display()

print("Interest:",Obj1.CalculateInterest())
print("----------------")

Obj2 = BankAccount("Pruthvi",8000)

Obj2.Deposit()
Obj2.Display()
print("Interest:",Obj2.CalculateInterest())
