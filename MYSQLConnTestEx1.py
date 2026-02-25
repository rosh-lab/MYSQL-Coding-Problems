#Program for demonstrating how to get connection from mysql
#MYSQLConnTestEx1.py
import mysql.connector
try:
    con=mysql.connector.connect(host="localhost",
                                user="root",
                                passwd="Rosh@12345")
    print("Type of con=",type(con))
    print("Python program got connection from MYSQL")
except mysql.connector.DatabaseError as db:
    print("Problem with MYSQL",db)