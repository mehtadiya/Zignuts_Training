from database import Database
from decimal import Decimal
class BankAccount:
    def __init__(self):
        self.db=Database()
        self.cursor=self.db.get_cursor()

    def create_account(self):
        username=input("Enter ur name")
        accountnumber=input("Enter ur acc no.")

        try:
            self.cursor.execute(
                "Insert into bank_account(user_name, account_number, balance) values(%s, %s, %s)",
                (username, accountnumber, Decimal("0.0"))
            )

            # permanently saves the changes.
            self.db.connection.commit()

            print("Account created successfully")

        except Exception as e:
            # cancels the transaction if something goes wrong.
            self.db.connection.rollback()
            print("Error ", e)

    def view_account(self):
        accountnumber=input("eneter ur number")

        
        self.cursor.execute(
            "Select * from bank_account where account_number=(%s)",
            (accountnumber,)
                # supposed to pass tuple so (accountnumber) will not work (,) comma is imp
        )

        account=self.cursor.fetchone()

        if account:
            print("Account Details")
            print("Username: ",account["user_name"])
            print("Account_number: ",account["account_number"])
            print("Balance: ",account["balance"])
        else:
            print("Account not found")

    def deposit(self):
        accountnumber=int(input("Enter Acc no"))

        try:
            amount=Decimal(input("Enter amount to deposit"))
    
            if not amount.is_finite() or amount<=0:
                print("Enter valid amount")
                return

            self.cursor.execute(
                "Update bank_account set balance=balance+(%s) where account_number=(%s)",
                (amount,accountnumber)
            ) 

            self.db.connection.commit()

            if self.cursor.rowcount >0:
                print("Amount deposited")
            else:
                print("No account found")

        except Exception as e:
            self.db.connection.rollback()
            print("Error:", e)

    def withdraw(self):
        accountnumber=int(input("Enter Acc no"))

        try:
            amount=Decimal(input("enter amount to withdraw: "))

            if not amount.is_finite() or amount <= 0:
                print("Enter a valid positive amount!")
                return

            self.cursor.execute(
                "Update bank_account set balance= balance -(%s) where account_number=(%s) and balance >=(%s)",
                (amount,accountnumber,amount)
            )

            self.db.connection.commit()

            if self.cursor.rowcount > 0:
                print("Withdrawal successful!")
            else:
                print("Account not found or insufficient balance!")

        except Exception as e:
            self.db.connection.rollback()
            print("error",e)

    def delete_account(self):
        accountnumber=int(input("Enter account no"))

        self.cursor.execute(
            "Delete from bank_account where account_number=(%s)",
            (accountnumber,)
        )

        self.db.connection.commit()

        if(self.cursor.rowcount>0):
            print("Account deleted ")
        else:
            print("No account found")

    def menu(self):
        while True:
            print("Enter 1 to create account, 2 to get acc details, 3 to deposit money, 4 to withdraw money, 5 to delete acc and 6 to exit this prog")
            choice=int(input("Enter ur choice"))

            match(choice):
                case 1:self.create_account()
                case 2:self.view_account()
                case 3:self.deposit()
                case 4:self.withdraw()
                case 5:self.delete_account()
                case 6:
                    print("Exited")
                    return
                case _:
                    print("Invalid")
                    return

if __name__== "__main__" :
    bank=BankAccount()

    if bank.cursor:
        bank.menu()

    bank.db.close_connection()









            

       