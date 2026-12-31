
import os
from openpyxl import Workbook
from database import get_connection


class ExcelReports:

    def export_report(self, query, headings, filename, sheet_name):

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = connection.cursor()

        try:
            cursor.execute(query)
            records = cursor.fetchall()

            workbook = Workbook()
            sheet = workbook.active
            sheet.title = sheet_name

            # Add column headings
            sheet.append(headings)

            # Add database records
            for record in records:
                sheet.append(record)

            # Create folder for Excel reports
            folder = "exported_reports"

            if not os.path.exists(folder):
                os.makedirs(folder)

            # Save Excel file
            file_path = os.path.join(folder, filename)

            workbook.save(file_path)

            print("\nExcel report exported successfully!")
            print("File location:", file_path)

        except Exception as error:
            print("Error exporting report:", error)

        finally:
            cursor.close()
            connection.close()

    def export_order_report(self):

        query = """
        SELECT orders.order_id,
               customers.name,
               orders.order_date,
               orders.total_amount,
               orders.order_status
        FROM orders
        JOIN customers
        ON orders.customer_id = customers.customer_id
        """

        headings = [
            "Order ID",
            "Customer Name",
            "Order Date",
            "Total Amount",
            "Order Status"
        ]

        self.export_report(
            query,
            headings,
            "order_report.xlsx",
            "Orders"
        )

    def export_product_stock_report(self):

        query = """
        SELECT products.product_id,
               products.product_name,
               categories.category_name,
               products.price,
               products.stock
        FROM products
        LEFT JOIN categories
        ON products.category_id = categories.category_id
        """

        headings = [
            "Product ID",
            "Product Name",
            "Category",
            "Price",
            "Available Stock"
        ]

        self.export_report(
            query,
            headings,
            "product_stock_report.xlsx",
            "Product Stock"
        )

    def export_customer_report(self):

        query = """
        SELECT customer_id, name, email, phone, address
        FROM customers
        """

        headings = [
            "Customer ID",
            "Name",
            "Email",
            "Phone",
            "Address"
        ]

        self.export_report(
            query,
            headings,
            "customer_report.xlsx",
            "Customers"
        )
