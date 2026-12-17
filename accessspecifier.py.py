class Demo:
    def __init__(self,name,age,password):
        self.name=name 
        self._age=age 
        self.__password=password 


    def privatepwd(self):
        return self.__password

obj=Demo("Ram",24,"ram@123")

print(obj.name)
print(obj._age)


print(obj.privatepwd())