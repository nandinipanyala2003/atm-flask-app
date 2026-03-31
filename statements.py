# users
from datetime import datetime   

users = {}

# statements
statements = {}

def register():
    username = input("Enter name:")
    useremail = input("Enter email:")
    password = input("Enter passwords:")

    if username not in users:
        users[username] = {
            'useremail': useremail,
            'userpassword': password,
            'Amount': 0
        }
        if username not in statements:
            statements[username] = {
                'deposit_statement': [],
                'withdraw_statements': []
            }
        return users
    else:
        return 'user name already existed'


def deposit():
    username = input()
    amount = int(input())

    if amount > 0:
        if amount <= 50000:
            if amount % 100 == 0:
                users[username]['Amount'] += amount

                deposit_time = datetime.now()
                deposit_data = (amount, deposit_time)

                statements[username]['deposit_statement'].append(deposit_data)
                return 'success'
            else:
                return 'amount should be multiple of 100'
        else:
            return 'amount shoud be lessthan 50k'
    else:
        return 'amount lessthan 0'


def statements_data():
    username = input()
    deposit_statement_data = statements[username]['deposit_statement']
    return deposit_statement_data


print(register())  
print(deposit())
print(statements_data())
