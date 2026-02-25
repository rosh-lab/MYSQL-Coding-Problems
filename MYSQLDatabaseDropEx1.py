#Program for dropping database in MYSQL
#MYSQLDatabaseDropEx1.py
import mysql.connector
def dropdatabase():
    try:
        con = mysql.connector.connect(host="127.0.0.1",
                                      user="root",
                                      passwd="Rosh@12345")
        cur = con.cursor()
        # Design Query and execute
        dd="drop database KVR"
        cur.execute(dd)
        print("Database Removed from MYSQL---Verify")
    except mysql.connector.DatabaseError as db:
        print("Problem with MYSQL", db)
#MAin program
dropdatabase()