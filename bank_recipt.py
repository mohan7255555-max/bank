import datetime
class BankAccount:
    def __init__(self,acc_no,name,balance=0):
        self.acc_no=acc_no
        self.name=name
        self.balance=balance
        self.transaction=[]

    def deposit(self,amount):
        if amount <= 0:
            print("invalid deposit amount!")
            return 
        self.balance+= amount
        self.transaction.append((datetime.datetime.now().strftime("%Y-%m-%d- %H:%M:%S"),"deposit",amount,self.balance))
        print(f"deposited $ {amount}. new balance: $ {self.balance}")

    def withdraw(self,amount):
        if amount <= 0:
            print("invalid withdrawel amount!")
            return
        if amount > self.balance:
            print("insufficient funds!")
            return
        self.balance -=amount
        self.transaction.append((datetime.datetime.now().strftime("%Y-%m-%d %H : %M : %S"),"withdraw",amount,self.balance ))
        print(f"withdraw $ {amount}.new balance: $ {self.balance}")

    def view_balance(self):
        print(f"account balance:${self.balance}")

    def view_statment(self):
        if not self.transaction:
            print("no transacction yet\n")
            return
        print("\n=====BANK STATEMENT======\n")
        print(f"Account holder:{self.name} | Account last 4 digit:{self.acc_no}")
        print("_"* 50)
        print(f"{'date & time':<20} | {'Type':<10} | {'amount':<10} | {'balance':<10}")
        print("_"*50)
        for date,ttype,amount,bal in self.transaction:
            print(f"{date:<20} | {ttype:<10} | {amount:<10} | {bal:<10}")
            print("_"*50)
        
    def save_to_file(self):
        filename = f"bank_statement_{self.acc_no}.txt"
        with open(filename,"w")as f:
            f.write(f"Account Holder: {self.name} \nAccount last 4digit:{self.acc_no}\nbalance:{self.balance}\n\n")
            f.write("date &time, type, amount, balance\n")
            for date, ttype,amount,bal in self.transaction:
                f.write(f"| {date} | {ttype} | {amount} | {bal} |\n")
                print("statement saved successfully{filename}\n ")
                

def main():
    print("\n=========WELLCOME TO VENKATESHAYA PVT BANK=========\n")
    name= input("enter your name: ")
    acc_no= input("enter your acc_last_4_digits: ")
    account=BankAccount(acc_no,name)
    while True:
     print("======MAIN MENU======\n")
     print("1) deposit money")
     print("2) withdraw money")
     print("3) view balance")
     print("4) view bank statement")
     print("5) save statement to file")
     print("6) exit")
     choice = input("enter your choice [1-6]: ")
     if choice == '1':
        try:
            amount = float(input("enter amount to deposit:"))
            account.deposit(amount)
        except ValueError:
                    print("invalid input!!")
     elif choice == '2':
        try:
            amount = float(input("enter amount to withdraw: "))
            account.withdraw(amount)
        except ValueError:
                    print("invalid input!!")
     elif choice ==  '3':
            account.view_balance()
     elif choice == '4':
            account.view_statment()
     elif choice == '5':
            account.save_to_file()
     elif choice== '6':
            print("==thank you for visiting venkateshaya bank==")
            break
     else:
            print("invalid choice! choose correct one..")
if __name__=="__main__":
    main()