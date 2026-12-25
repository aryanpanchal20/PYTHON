import sqlite3

con=sqlite3.connect("product.db")

cur=con.cursor()

# cur.execute("""
#     create table if not exists product(
#     id integer primary key autoincrement,
#     name varchar(100) not null,
#     price decimal(10,2) not null,
#     qty integer not null,
#     mfg date ,
#     expiry date
#     )
# """)

# con.commit()
# print("table created")

#1. Insert 5 different products into the table.

no=int(input("Enter how many product you want to add!"))

for i in range(no):
    name=input("Enter product name :")
    price = float(input("Enter price: "))
    qty = int(input("Enter quantity: "))
    mfg = input("Enter manufacturing date (YYYY-MM-DD): ")
    expiry = input("Enter expiry date (YYYY-MM-DD): ")

    cur.execute("""
    insert into product(name,price,qty,mfg,expiry)
    values(?,?,?,?,?)
""",(name,price,qty,mfg,expiry))


con.commit()

#2. Display all products.

# cur.execute("SELECT * FROM product")

# data=cur.fetchall()

# for i in data:
#     print(i)


#3. Display product details using product ID.

# pid=int(input("Enter product ID to search"))

# cur.execute("""
#     SELECT * FROM product
#     WHERE id = ?
# """, (pid,))

# data = cur.fetchone()

# if data:
#     print(data)
# else:
#     print("product not found")


# 4. Search product by name.

# pname = input("Enter product name to search: ")

# cur.execute("""
#     SELECT * FROM product
#     WHERE name LIKE ?
# """,(pname,))

# data = cur.fetchone()

# if data:
#     for i in data:
#         print(i)
# else:
#     print("Product not found!")


#5. Update the price of a particular product

# pid = int(input("Enter product ID: "))
# new_price = float(input("Enter new price: "))

# cur.execute("""
#     UPDATE product
#     SET price = ?
#     WHERE id = ?
# """, (new_price, pid))

# con.commit()


#6. Update the quantity of a product.

# 6. Update product quantity.

# pid = int(input("Enter product ID: "))
# new_qty = int(input("Enter new quantity: "))

# cur.execute("""
#     UPDATE product
#     SET qty = ?
#     WHERE id = ?
# """, (new_qty, pid))

# con.commit()

#7. Increase the price of all products by 10%.

# cur.execute("""
#     UPDATE product
#     SET price = price * 1.10
# """)

# con.commit()

# print("All product prices increased by 10%!")

#8. Display products whose price is greater than 500.

# 8. Display products where price > 500.

# cur.execute("""
#     SELECT * FROM product
#     WHERE price > 500
# """)

# data = cur.fetchall()

# for i in data:
#     print(i)

#9. Display products whose quantity is less than 10.

# cur.execute("""
#     SELECT * FROM product
#     WHERE qty < 10
# """)

# data = cur.fetchall()

# for i in data:
#     print(i)

#10. Sort products by price in ascending order.

# cur.execute("""
#     SELECT * FROM product
#     ORDER BY price ASC
# """)

# data = cur.fetchall()

# for i in data:
#     print(i)

#11. Sort products by price in decending order.

# cur.execute("""
#     SELECT * FROM product
#     ORDER BY price desc
# """)

# data = cur.fetchall()

# for i in data:
#     print(i)

# 12.  Display products according to manufacturing date.

# cur.execute("""
#     select * from product
#     order by mfg asc
# """)

# data = cur.fetchall()

# for i in data:
#     print(i)

# 18. display products having quantity between 10 and 50.

# cur.execute("""
#     select * from product
#     where qty between 5 and 10
# """)

# data = cur.fetchall()

# for i in data:
#     print(i)

#16. Find the highest and lowest product price.

# 16. find highest and lowest product price.

# cur.execute("""
#     select max(price), min(price)
#     from product
# """)

# data = cur.fetchone()

# print("highest price:", data[0])
# print("lowest price:", data[1])

# pid = int(input("Enter product ID to delete: "))

# cur.execute("""
#     delete from product where id=?
# """,(pid,))

# print("Product deleted!")

# con.commit()

# 15. Find the total number of products

# cur.execute("""
#     select count(*) from product
# """)

# data = cur.fetchone()

# print("total products:", data[0])

#13. Display products whose expiry date is within the next 30 days

cur.execute("""
    select 
""")