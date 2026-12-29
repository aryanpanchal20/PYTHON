
import mysql.connector

def get_connection():

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="ecommerce_db"
        )

        if connection.is_connected():
            print("Database connected successfully!")
            return connection

    except mysql.connector.Error as error:
        print("Database connection failed:", error)
        return None


def create_tables():

    connection = get_connection()

    if connection is None:
        print("Unable to create tables because database connection failed.")
        return

    cursor = connection.cursor()

    try:


        #1.CUSTOMER TABLE

        cursor.execute("""
            create table if not exists customers(
                customer_id int auto_increment primary key,
                name varchar(100) not null,
                email varchar(100) unique not null,
                phone varchar(12),
                address varchar(300)
            )

        """)



        #2.CATEGORIES TABLE

        cursor.execute("""
            create table if not exists categories(
                category_id int auto_increment primary key,
                category_name varchar(100) not null unique,
                description varchar(300)
            )

        """)



        #3.PRODUCT TABLE

        cursor.execute("""
            create table if not exists products(
                product_id int auto_increment primary key,
                product_name varchar(100) not null,
                category_id int,
                price decimal(10,2) not null,
                stock int default 0,
                description varchar(250),
                foreign key(category_id) references categories(category_id)
            
            )
        """)


        #4.ORDER TABLE

        cursor.execute("""
            create table if not exists orders(
                order_id int auto_increment primary key,
                customer_id int not null,
                order_date datetime default current_timestamp,
                total_amount decimal(10,2) not null,
                order_status varchar(30) default "Pending",
                foreign key(customer_id) references customers(customer_id)
            
            )
        """)



        #5.ORDER ITEM TABLE

        cursor.execute("""
            create table if not exists order_items(
                order_item_id int auto_increment primary key,
                order_id int not null,
                product_id int not null,
                quantity int not null,
                price decimal(10,2) not null,
                foreign key(order_id) references orders(order_id),
                foreign key(product_id) references products(product_id)
            
            
            )
        """)



        #6.PAYMENT TABLE

        cursor.execute("""
            create table if not exists payments(
                payment_id int auto_increment primary key,
                order_id int not null unique,
                payment_date datetime default current_timestamp,
                payment_method varchar(100),
                payment_amount decimal(10,2) not null,
                payment_status varchar(30) default "Pending",
                foreign key (order_id) references orders(order_id)
            )
        """)

        connection.commit()
        print("\nAll six tables created successfully!")



        cursor.execute("SHOW TABLES")

        tables = cursor.fetchall()

        print("\nTables created in ecommerce_db:")

        for table in tables:
            print(table[0])

    except mysql.connector.Error as error:
        print("Database error:", error)

    finally:
        cursor.close()
        connection.close()
        print("Database connection closed.")