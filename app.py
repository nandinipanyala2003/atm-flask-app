from flask import Flask,request,redirect,url_for,render_template,make_response
app=Flask(__name__)
from datetime import datetime
users={}     #user data storage
statements={}   #user statements data storage
@app.route('/')
def home():
    return render_template('welcome.html')
@app.route('/register' ,methods=['GET','POST'])
def register():
    if request.method=='POST':
        print(request.form)
        username=request.form['username']
        useremail=request.form['email']
        usernumber=request.form['ph_no']
        password=request.form['password']
        conformpassword=request.form['cpassword']
        if username not in users:
            users[username]={'useremail':useremail,'user_phno':usernumber,'userpassword':password,'Amount':0}
            # return users
            if username not in statements:
                statements[username] = {'deposit_statement':[],'withdraw_statement':[]}
                               
            return redirect(url_for('login'))
        else:
            return 'user already existed'
    return render_template('register.html')
@app.route('/login',methods=['GET','POST'])
def login():
     if request.method=='POST':
         login_name=request.form['name']
         login_email=request.form['useremail']
         login_password=request.form['password']
         if login_name in users:
             stored_password=users[login_name]['userpassword']
            #  print(stored_password)
             if stored_password==login_password:
                resp=make_response(redirect(url_for('dashboard')))
                resp.set_cookie('user',login_name)#key=user , value= login_name
                return resp
                #  return 'dashboard'
                # return redirect(url_for('dashboard'))
             else:
                 return 'incorrect password'
         else:
             return ' pls ckeck again incorrect '  \
             ' username '            
     return render_template('login.html')
@app.route('/dashboard')
def dashboard():
    if request.cookies.get('user'):
        username=request.cookies.get('user')
        return render_template('dashboard.html',username=username)
    else:
        return 'please login first'
@app.route('/deposit',methods=['GET','POST'])
def deposit():
    if request.cookies.get('user'):
        if request.method=='POST':
            deposit_amount=int(request.form['amount'])
            if deposit_amount>0:
                if deposit_amount<=50000:
                    if deposit_amount%100==0:
                        username=request.cookies.get('user') # user data in cookie
                        users[username]['Amount']=users[username]['Amount']+deposit_amount
                        deposit_time = datetime.now()     #generates current time
                        deposit_date=(deposit_amount,deposit_time)
                        statements[username]['deposit_statement'].append(deposit_date)
                        # return users
                        return redirect(url_for('balance'))
                    else:
                        return 'amount should be multiple of 100'
                else:
                    return 'amount exceeded than 50000'
            else:
                return 'amount should be positive values'
        return render_template('deposit.html')
    else:
        return "please login first"   
@app.route('/withdraw',methods=['GET','POST'])
def withdraw():
    if request.cookies.get('user'):
        if request.method=='POST': #front end nunchi a request ayithey accept cheisddo adhi ikkada store ayyiddi
            withdraw_amount=int(request.form['amount']) #explicit conversion because initially str format lo vastundhi '1000'
            if withdraw_amount>0:
                if withdraw_amount<=50000:
                    if withdraw_amount%100==0:
                        username=request.cookies.get('user') #fetching  user name from cookie data who have logged in
                        balance_amount=users[username]['Amount']
                        if balance_amount>=withdraw_amount:
                            # users[username]['Amount']=users[username]['Amount']-withdraw_amount
                            users[username]['Amount']=balance_amount-withdraw_amount
                            withdraw_time = datetime.now()  #generates current time
                            withdraw_data = (withdraw_amount, withdraw_time)
                            statements[username]['withdraw_statement'].append(withdraw_data)
                            return redirect(url_for('balance'))
                            # return users
                        else:
                            return "Insuffient balance amount"
                    else:
                        return 'amount should be multiple of 100'
                else:
                    return 'amount exceeded than 50000'
            else:
                return 'amount should be positive values'
        return render_template('withdraw.html')
    else:
        return "please login first"   
@app.route('/balance',methods=['GET','POST'])
def balance():
   if request.cookies.get('user'):
       balance_amount=users[request.cookies.get('user')]['Amount']
       return render_template('balance.html',balance_amount=balance_amount)
   else:
       return' please login to Check balance' 
@app.route('/userstatements',methods=['GET'])
def userstatements():
    if request.cookies.get('user'):
        username = request.cookies.get('user')
        # statements_info = statements[username]
        deposit_statement_info = statements[username]['deposit_statement']
        withdraw_statement_info = statements[username]['withdraw_statement']
        return render_template('ministatements.html', deposit_statement_info = deposit_statement_info, withdraw_statement_info = withdraw_statement_info)
    else:
        'plz login to check statements' 
@app.route('/ueserlogout')
def userlogout():
    if request.cookies.get('user'):
        # username = request.cookies.get('user')
        resp = make_response(redirect(url_for('login')))
        resp.delete_cookie('user')
        return resp
    else:
        return 'plz login to logout'
@app.route('/userdelete')
def userdelete():
    if request.cookies.get('user'):
        username = request.cookies.get('user')
        users.pop(username)
        dele = make_response(redirect(url_for('home')))
        dele.delete_cookie('user')
        return dele
    else:
        return 'plz login to your account first'    
@app.route('/dummy') #jinja syntax 
def dummy():
    data = users
    return render_template('dummy.html',data = data)
    # name = 'nandu'
    # age = 21
    # return render_template('dummy.html',name=name,age=age)
if __name__ == "__main__":
    app.run(debug=True,use_reloader=True)