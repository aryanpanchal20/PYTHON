from methodoverriding1 import *
class child(parent):
    def show(self):
        super().show()
        print("I am Child")

c=child()
c.show()
parent.show(c)