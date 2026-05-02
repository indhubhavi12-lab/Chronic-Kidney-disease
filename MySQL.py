import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",
    database="ckd_db"
)

cursor = conn.cursor()

cursor.execute("""
INSERT INTO records (glucose, urea, creatinine, pcv, wbc, result)
VALUES (%s,%s,%s,%s,%s,%s)
""", (*data, result))

conn.commit()