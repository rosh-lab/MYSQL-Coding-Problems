#Program for demonstrating how to get connection from mysql
#MYSQLConnTestEx2.py
import mysql.connector
try:
    con=mysql.connector.connect(host="127.0.0.1",
                                user="root",
                                passwd="Rosh@12345")
    print("Type of con=",type(con))
    print("Python program got connection from MYSQL")
except mysql.connector.DatabaseError as db:
    print("Problem with MYSQL",db)