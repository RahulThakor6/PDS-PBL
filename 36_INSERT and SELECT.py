import mysql.connector

conn = mysql.connector.connect(
    host="localhost", 
    user="username", 
    password="password", 
    database="testdb"
)
cursor = conn.cursor()

# INSERT
cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", 
               ("John Doe", "john@example.com"))
conn.commit()
print(f"{cursor.rowcount} record inserted.")

# SELECT
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.close()
conn.close()
