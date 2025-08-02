
class Accounts:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def account_details(self):
        details = {
            "owner": self.owner,
            "balance": self.balance
        }
        print(details)


class Deposits_withdrawals:
    def deposit(self, account_obj, amount):
        account_obj.balance += amount
        print(f"{account_obj.owner} deposited R{amount}")

    def withdrawal(self,account_obj,amount):
        account_obj.balance -=amount
        print(f"{account_obj.owner} withdrawn R{amount}")

    def transfair():
        pass

# mychanges
# Create account objects
account3 = Accounts("john", 20)
account2 = Accounts("smith", 50)

# Create operations object
bankoperations = Deposits_withdrawals()

# Perform deposits
bankoperations.deposit(account3, 150)
bankoperations.deposit(account2, 23)

bankoperations.withdrawal(account3, 4)
bankoperations.withdrawal(account2, 1)

bankoperations.transfair()

# Show updated account info
account2.account_details()
account3.account_details()

