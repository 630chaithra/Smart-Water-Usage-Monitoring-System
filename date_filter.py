import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


def open_date_filter():

    window = tk.Toplevel()
    window.title("Date-wise Water Usage Filter")
    window.geometry("750x500")

    tk.Label(
        window,
        text="Date-wise Water Usage Filter",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    # Start Date
    tk.Label(window, text="Start Date (YYYY-MM-DD)").pack()
    start_entry = tk.Entry(window, width=25)
    start_entry.pack(pady=5)

    # End Date
    tk.Label(window, text="End Date (YYYY-MM-DD)").pack()
    end_entry = tk.Entry(window, width=25)
    end_entry.pack(pady=5)

    # Table
    columns = ("Name", "Date", "Water Used", "Location")

    tree = ttk.Treeview(
        window,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150)

    tree.pack(fill="both", expand=True, padx=15, pady=15)

    def filter_records():

        start_date = start_entry.get().strip()
        end_date = end_entry.get().strip()

        if not start_date or not end_date:
            messagebox.showerror(
                "Error",
                "Please enter both dates",
                parent=window
            )
            return

        connection = connect_db()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT user_name, usage_date, water_used, location
                FROM water_usage
                WHERE usage_date BETWEEN %s AND %s
                ORDER BY usage_date
            """

            cursor.execute(query, (start_date, end_date))

            records = cursor.fetchall()

            for item in tree.get_children():
                tree.delete(item)

            if not records:
                messagebox.showinfo(
                    "Result",
                    "No records found for this date range",
                    parent=window
                )
                return

            for record in records:
                tree.insert("", "end", values=record)

        except Exception as e:
            messagebox.showerror("Database Error", str(e), parent=window)

        finally:
            if cursor:
                cursor.close()
            connection.close()

    tk.Button(
        window,
        text="Filter Records",
        command=filter_records,
        font=("Arial", 11, "bold")
    ).pack(pady=10)