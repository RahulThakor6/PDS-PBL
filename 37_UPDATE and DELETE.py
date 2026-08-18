import mysql.connector

conn = mysql.connector.connect(
    host="localhost", 
    user="username", 
    password="password", 
    database="testdb"
)
cursor = conn.cursor()

# UPDATE
cursor.execute("UPDATE users SET email = %s WHERE name = %s", 
               ("john.new@email.com", "John Doe"))
conn.commit()
print(f"{cursor.rowcount} record(s) updated")

# DELETE
cursor.execute("DELETE FROM users WHERE name = %s", ("John Doe",))
conn.commit()
print(f"{cursor.rowcount} record(s) deleted")

cursor.close()
conn.close()
