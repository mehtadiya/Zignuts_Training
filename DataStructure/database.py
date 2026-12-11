import mysql.connector

from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()

MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")

class Database:
    def __init__(self):
        try:
            self.connection=mysql.connector.connect(
                host="localhost",
                user="root",
                password=MYSQL_PASSWORD,
                database="bank_db",
                port=3307
            )

            if self.connection.is_connected():
                print("Successfully connected to MySQL!")

        except Error as e:
            print("Database connection failed")
            self.connection= None
            
    # used to exectute sql queries
    def get_cursor(self):
        if self.connection and self.connection.is_connected():
            return self.connection.cursor(dictionary=True)
        
        print("Database is not connected!")
        return None

    def close_connection(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("MySql connection closed")


if __name__ == "__main__":
    db = Database()

    if db.connection and db.connection.is_connected():
        print("Database is ready to use!")

    db.close_connection()