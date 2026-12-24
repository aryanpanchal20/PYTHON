import sqlite3

con=sqlite3.connect("python51.db")
print("Database created!")

cur=con.cursor()

cur.execute("""

    create table if not exists student(
        id integer primary key,
        name text not null,
        age integer check(age>=18)
    )
""")

print("teble created")

#INPUT

# id=int(input("Enter ID"))
# name=input("Enter Name")
# age=int(input("Enter Age"))

# cur.execute("""
#     insert into student(id,name,age)
#     values(?,?,?) 
# """,(id,name,age))

# con.commit()


# cur.execute("""

# select * from student where id="2"
# """)


# print("values inserted!")

# data=cur.fetchall()

# for i in data:
#     print(i)

#DISPLAY
# cur.execute("""
#     select * form student where id="1"
# """)

# data=cur.fetchone()

# # data=cur.fetchmany(2)
# print(data)

# print("data created3")
#UPDATE
# cur.execute("""

# update student set age=25 where id=2
# """)

# con.commit()

# print("UPDATED")
#DELETE
cur.execute("""
    delete from student where id=4

"""
)

con.commit()
print("DELETED")