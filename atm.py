# write a program to accept name,email,password from user dynamically and store multi user details. Update a particular user details,delete a particular user details
def addDetails():
    name,email,password=input('enter name,email,password with space:').split()
    print(name,email,password)
    dict[name]=[email,password]
def updateDetails():
    name=input('enter name to update:')
    if name in dic:
        choice1=int(input('enter 1 to update email and 2 to update password:'))
        if choice1==1:
            email=input('enter new email:')
            dic[name][0]=email
        else:
            password=input('enter new password:')
            dic[name][1]=password
    else:
        print('name not found....')
def showDetails():
    name=input('enter name to show its details:')
    if name in dic:
        print(f'Name: {name}\nEmail: {dic[name][0]}\nPassword: {dic[name][1]}')
    else:
        print('name not found....')
dic={}
while True:
    choice=int(input('enter 1 to add new data, 2 to update existing data, 3 to show data and 4 to exit:'))
    if choice==1:
        addDetails()
    elif choice==2:
        updateDetails()
    elif choice==3:
        showDetails()
    else:
        print('Over....')
        break