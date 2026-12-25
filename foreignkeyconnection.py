import sqlite3

con=sqlite3.connect("Foreign.db")

cur=con.cursor()

# cur.execute("""
#     create table if not exists Department(
#     dept_id integer primary key autoincrement,
#     name varchar(30) not null,
#     loc varchar(30) not null
#     )
# """)



# cur.execute("""
#     create table if not exists Employee(
#     id integer primary key autoincrement,
#     name varchar(30) not null,
#     designation varchar(30) not null,
#     salary decimal(10,2) not null,
#     dept_id integer,
#     foreign key(dept_id)
#     references Department(dept_id)
#     )
# """)

# print("table created")


# cur.execute("""

#     insert into Department(name,loc) values(?,?)
# """,(input("enter dept name "),input("enter dept location ")))

# con.commit()


# cur.execute("""

#     insert into Employee(name,designation,salary,dept_id) values(?,?,?,?)
# """,(input("enter emp name "),input("enter designation "),input("enter salary"),input("enter dept id ")))

# con.commit()

# cur.execute("""

#     select name,dname from Employee join Department ON Employee.dept_id=Department.dept_id
# """)
# data=cur.fetchall()
# print(data)


# cur.execute("""

#     select name,salary from Employee join Department 
#     ON Employee.dept_id=Department.Dept_id
#     where loc="PUNE"
# """)

# data=cur.fetchall()
# print(data)



cur.execute("""

    select name,salary,salary*12 as AnuualSalary from Employee join Department 
    ON Employee.dept_id=Department.Dept_id
    where salary>=3000
""")

data=cur.fetchall()

print("NAME  SALARY  ANNUAL SALARY")
for i in data:
    print(i)
