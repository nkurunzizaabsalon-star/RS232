import mysql.connector

db = mysql.connector.connect(host="localhost", user="root",
                             password="", database="voitures")
cur = db.cursor()

cur.execute("SHOW TABLES")
print("Tables de la base voitures :")
for table in cur:
    print(" -", table[0])

cur.close()
db.close()