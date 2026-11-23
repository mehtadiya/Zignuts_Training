// Create a class BankAccount with methods to deposit, withdraw and check the current balance.


class BankAccount{
    constructor(currentBalance=0){
        this.currentBalance=currentBalance;
    }
    deposit(balance){
       this.currentBalance=this.currentBalance + balance;
    }

    withdraw(balance){
        if(this.currentBalance >= balance){
            this.currentBalance=this.currentBalance - balance;

        }else{
            console.log( "U do not have that much balance");
        }
    }

    displayBalance(){
        console.log(this.currentBalance) ;
    }
}

let b1=new BankAccount();
b1.displayBalance();
b1.deposit(2000);
b1.withdraw(1500);
b1.displayBalance();
b1.withdraw(1500);

let b2 = new BankAccount(5000);
b2.displayBalance();