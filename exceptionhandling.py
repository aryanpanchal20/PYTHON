# # print("--------")
# # try:
# #     print(10/0)
# # except ZeroDivisionError as e:
# #     print(e)
# # print("---------")

# try:
#     ip=int(input("Enetr your age"))
#     print(ip/0)
# except Exception as e:
#     print(e)

#multiple ecsept blocks

# try:
#     ip=int(input("Enetr your age"))
#     print(ip/0)
# except ValueError:
#     print("age cant be characters")
# except ZeroDivisionError:
#     print("Number cant divide by zero")

#else and finally block:

# try:
#     ip=int(input("Enetr your age"))
#     print(ip/2)
# except :
#     print("something went wrong")
# else:
#     print("when no exception occurs then only else block wik=ll execute")
# finally:
#     print("I am always execute if there is exception or not")

#custom exception

class pwDonnotMatch(Exception):
    pass

try:
    if 1234==int(input("Enter your password to check")):

        print("Password match")
    else:
        raise pwDonnotMatch("Password not matched")
except pwDonnotMatch as e:
    print(e)