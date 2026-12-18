
# Day 2 - Python Cybersecurity
# Project: Login Security Checker

username = "admin"
failed_attempts = 6
account_locked = False

print("==== LOGIN SECURITY CHECKER ====")

if failed_attempts >= 10:
     account_locked = True
     print("Critical warning")

elif failed_attempts >= 5:
     account_locked = True
     print ("Warning: account should be locked!")  
     
elif failed_attempts >= 3:
    print("Warning: Too many failed login attempts!")

elif failed_attempts == 0:
        print("no failed login attempts.")



else:
    print("login status: Normal")

if account_locked == True:
    print("Account status: Locked")
else:
    print("account status: Active")
