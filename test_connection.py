from database import connect_db

connection = connect_db()

if connection:
    print("Python connected to MySQL successfully!")
    connection.close()
else:
    print("Connection failed!")