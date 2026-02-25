#Program for demonstrating how to create cursor object..
#MYSQLCursorEx.py
import mysql.connector
try:
    con=mysql.connector.connect(host="127.0.0.1",
                                user="root",
                                passwd="Rosh@12345")
    print("Type of con=",type(con))
    print("Python program got connection from MYSQL")
    print("--------------------------------------")
    cur=con.cursor()
    print("Type of cur=",type(cur))
    print("Python program created cursor object")
except mysql.connector.DatabaseError as db:
    print("Problem with MYSQL",db)