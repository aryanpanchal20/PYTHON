class custexception(Exception):
    pass


print("========BANK SYSTEM==========")
a =int(input("Enter amount to be withdraw"))

try:    
    if a>0 and a<1000:
        print(f"{a} Withdrwan")
    else:
        raise custexception("Amount is invalid")
except custexception as e:
    print(e)
