from abstraction1 import A

class B(A):
    def show(self):
        super().show()
        print("HI HI HI")


b=B()
b.show()
