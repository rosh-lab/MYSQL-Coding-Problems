#Program for creating database in MYSQL
#MYSQLDatabaseCreateEx1.py
import mysql.connector
def createdatabase():
    try:
        con = mysql.connector.connect(host="127.0.0.1",
                                      user="root",
                                      passwd="Rosh@12345")
        cur = con.cursor()
        # Design Query and execute
        dc="create database KVR"
        cur.execute(dc)
        print("Database created in MYSQL---Verify")
    except mysql.connector.DatabaseError as db:
        print("Problem with MYSQL", db)
#MAin program
createdatabase()