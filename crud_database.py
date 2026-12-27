from mysql1 import *

cur=con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS customer (
        id INT PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(50),
        age INT
    )
""")

con.commit()


#adding customer:

def add_customer():
    cur.execute("""

    insert into customer(name,age) values(%s,%s)

    """,(input("Enter your name :"),input("Enter your age :")))

    con.commit()

    print("Data Inserted!")


def display_customer():
    cur.execute("select * from customer")

    data = cur.fetchall()

    for i in data:
        print(i)



def update_customer():

    id = int(input("Enter customer ID: "))
    name = input("Enter customer name: ")
    age = int(input("Enter customer age: "))

    cur.execute("""
        UPDATE customer
        SET name=%s, age=%s
        WHERE id=%s
    """, (name, age, id))

    con.commit()

def delete_customer():

    id = int(input("Enter customer ID: "))

    cur.execute("DELETE FROM customer WHERE id=%s", (id,))

    con.commit()

def cust_sorting():

    print("1.Do you want to sort by ID")
    print("\n2.Do you want to sort by NAME")
    ch=int(input("Enter your choice : "))


    if ch==1:

        print("\n1. Ascending")
        print("2. Descending")
        
        order = int(input("Enter sorting order: "))

        if order==1:

            cur.execute("select * from customer order by id asc ")
            data=cur.fetchall()
            for i in data:
                print(i)
        elif order==2:
            cur.execute("select * from customer order by id desc ")
            data=cur.fetchall()
            for i in data:
                            print(i)


    if ch==2:

         print("\n1. Ascending")
         print("2. Descending")
                
    order = int(input("Enter sorting order: "))
        
    if order==1:
        
                    cur.execute("select * from customer order by name asc ")
                    data=cur.fetchall()
                    for i in data:
                        print(i)
    elif order==2:
                    cur.execute("select * from customer order by name desc ")
                    data=cur.fetchall()
                    for i in data:
                                    print(i)

       
