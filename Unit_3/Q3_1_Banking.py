# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts=0
    interest_rate=4.0
    def __init__(self,number):
        if not self.validate(number):raise ValueError('Use 6 digits')
        self._number=number;self.__balance=0;self.history=[];BankAccount.total_accounts+=1
    @staticmethod
    def validate(number):return len(number)==6 and number.isdigit()
    @classmethod
    def update_rate(cls,rate):cls.interest_rate=rate
    def deposit(self,amount):
        if not amount>0:raise ValueError('Positive amount required')
        self.__balance+=amount;self.history.append(('Deposit',amount))
    def withdraw(self,amount):
        if not 0<amount<=self.__balance:raise ValueError('Invalid amount or insufficient balance')
        self.__balance-=amount;self.history.append(('Withdrawal',amount))
    def transfer(self,other,amount):
        if other is self:raise ValueError('Different account required')
        self.withdraw(amount);other.deposit(amount)
    def show(self):print(self._number,self.__balance,self.history)
accounts={}
while True:
    c=input('1 Create 2 Deposit 3 Withdraw 4 Transfer 5 Show 6 Rate 0 Exit: ')
    if c=='0':break
    try:
        if c=='6':BankAccount.update_rate(float(input('Rate: ')));continue
        if c not in ('1','2','3','4','5'):continue
        n=input('Account: ')
        if c=='1':
            if n in accounts:raise ValueError('Already exists')
            accounts[n]=BankAccount(n)
        elif c=='2':accounts[n].deposit(float(input('Amount: ')))
        elif c=='3':accounts[n].withdraw(float(input('Amount: ')))
        elif c=='4':accounts[n].transfer(accounts[input('Destination: ')],float(input('Amount: ')))
        else:accounts[n].show()
    except (ValueError,KeyError) as e:print('Error:',e)
print('Accounts:',BankAccount.total_accounts,'Rate:',BankAccount.interest_rate)
