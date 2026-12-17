
class Employee:

    def accept(self):
        self.empid = int(input("Enter employee ID: "))
        self.empname = input("Enter employee name: ")
        self.salary = float(input("Enter employee salary: "))

    def display(self):
        print("Employee ID:", self.empid)
        print("Employee Name:", self.empname)
        print("Employee Salary:", self.salary)


class Manager(Employee):

    def getdata(self):
        self.accept()
        self.bonus = int(input("Enter bonus: "))

    def putdata(self):
        self.display()
        print("Employee Bonus:", self.bonus)


class Developer(Employee):

    def inputdata(self):
        self.accept()
        self.noofhr = int(input("Enter number of hours: "))

    def displaydata(self):
        self.display()
        print("Number of Hours:", self.noofhr)


m1 = Manager()
m1.getdata()
m1.putdata()

d1 = Developer()
d1.inputdata()
d1.displaydata()
