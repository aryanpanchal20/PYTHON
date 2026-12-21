from gpay import *
from phonepay import *
from cash import *

def payment(obj):
    obj.pay(1)

choice=int(input("1.Gpay\n2.Phonepay\n3.Cash\n"))

if choice==1:
    payment(Gpay())
elif choice==2:
    payment(Phonepay())
elif choice==3:
    payment(Cash())
else:
    print("Inavaid choice")
