
import random
import time

class LoginSystem:
    def __init__(self, name, password):
        self.name = name
        self.__password = password
        self.logged_in = False

    def OtpLogin(self):
        otp = random.randint(100000, 999999)

        print("Your OTP:", otp)

        start_time = time.time()
        expiry_time = 10

        userotp = input("Enter OTP: ")

        if time.time() - start_time >= expiry_time:
            print("OTP EXPIRED")
            return

        if userotp == str(otp):
            print("OTP LOGIN SUCCESSFUL")
            
            return
        else:
            print("INVALID OTP")
            print("OTP VERIFICATION FAILED")

    def login(self):
        for i in range(3):
            name = input("Enter your name: ")
            password = input("Enter your password: ")

            if self.name == name and self.__password == password:
                print("LOGIN SUCCESSFUL")
                self.logged_in = True
                return
            else:
                print("INVALID CREDENTIALS")
                print("Attempts remaining:", 2 - i)

        choice = input("DO YOU WANT OTP LOGIN? (y/n): ")

        if choice.lower() == "y":
            self.OtpLogin()

    def updatepwd(self):
        if not self.logged_in:
            print("Please login first!")
            return

        oldpass = input("Enter old password: ")

        if self.__password == oldpass:
            newpass = input("Enter new password: ")
            self.__password = newpass
            print("Password Updated Successfully")
        else:
            print("Password doesn't match")

   




obj = LoginSystem("ram", "1234")

obj.login()
obj.updatepwd()
