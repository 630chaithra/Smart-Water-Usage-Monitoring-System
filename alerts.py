from tkinter import messagebox
from database import connect_db


def check_water_usage():

    connection = connect_db()

    if connection is None:
        print("Database connection failed")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT user_name, usage_date, water_used, location
        FROM water_usage
        ORDER BY usage_date DESC
        LIMIT 1
        """

        cursor.execute(query)
        record = cursor.fetchone()

        if record is None:
            print("No water usage records found")
            return

        print("Latest Water Usage Record:")
        print("User:", record[0])
        print("Date:", record[1])
        print("Water Used:", record[2], "Litres")
        print("Location:", record[3])
        if record[2] > 200:
            messagebox.showwarning(
                "High Water Consumption",
                f"Water usage is {record[2]} Litres.\n"
                "Please check for possible water wastage."
    )
        else:
            messagebox.showinfo(
        "Water Usage Status",
        "Water consumption is within the limit."
    )


    except Exception as error:
        print("Error:", error)

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


if __name__ == "__main__":
    check_water_usage()
