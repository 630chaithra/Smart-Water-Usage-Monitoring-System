from database import connect_db

def add_water_usage(user_name, usage_date, water_used, location, notes):
    connection = connect_db()

    if connection:
        try:
            cursor = connection.cursor()

            query = """
            INSERT INTO water_usage
            (user_name, usage_date, water_used, location, notes)
            VALUES (%s, %s, %s, %s, %s)
            """

            values = (user_name, usage_date, water_used, location, notes)

            cursor.execute(query, values)
            connection.commit()

            print("Water usage record added successfully!")

        except Exception as error:
            print("Error:", error)

        finally:
            cursor.close()
            connection.close()