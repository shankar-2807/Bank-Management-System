from Admin import Admin

ch = 0

while(ch != '2'):
    print('''Please select option:
    1. Login
    2. Exit''')
    ch = input("Enter choice:")
    if(ch == '1'):
        uname = input("Enter username:")
        passw = input("Enter password:")
        if(uname == 'admin' and passw == '1234'):
            a1 = Admin()
        else:
            print('Invalid Credentials. Please try again.')
    elif(ch == '2'):
        print("Thank you!")
    else:
        print("Invalid choice.....")

