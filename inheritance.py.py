class A:
    def hello(self):
        print("Hello A")

class B(A):
    def welcome(self):
        print("Hello B")

b1=B()
b1.hello()
b1.welcome()