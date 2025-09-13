atm_user_id = 10
atm_user_pin = 1234

inputid = int(input("Enter your user ID: "))
inputpin = int(input("enter your PIN: "))

if atm_user_id == inputid and atm_user_pin == inputpin:
    print("Login successful")

else:
    print("login failed")