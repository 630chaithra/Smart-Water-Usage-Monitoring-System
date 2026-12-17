
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db
from datetime import datetime


def open_records_window():

    # Create window
    window = tk.Toplevel()
    window.title("Water Usage Records")
    window.geometry("1000x550")
    window.configure(bg="#EAF4F4")

    # Heading
    heading = tk.Label(
        window,
        text="Water Usage Records",
        font=("Arial", 20, "bold"),
        bg="#EAF4F4"
    )
    heading.pack(pady=20)

    # Date Filter Section
    filter_frame = tk.Frame(window, bg="#EAF4F4")
    filter_frame.pack(pady=10)

    # Start Date
    tk.Label(
        filter_frame,
        text="Start Date (YYYY-MM-DD):",
        bg="#EAF4F4",
        font=("Arial", 10)
    ).grid(row=0, column=0, padx=5)

    start_date_entry = tk.Entry(
        filter_frame,
        width=15,
        font=("Arial", 10)
    )
    start_date_entry.grid(row=0, column=1, padx=5)

    # End Date
    tk.Label(
        filter_frame,
        text="End Date (YYYY-MM-DD):",
        bg="#EAF4F4",
        font=("Arial", 10)
    ).grid(row=0, column=2, padx=5)

    end_date_entry = tk.Entry(
        filter_frame,
        width=15,
        font=("Arial", 10)
    )
    end_date_entry.grid(row=0, column=3, padx=5)

    # Create Table
    columns = (
        "ID", "User Name", "Date",
        "Water Used", "Location", "Notes"
    )

    table = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=15
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=150)

    table.pack(
        padx=20,
        pady=10,
        fill="both",
        expand=True
    )

    # Fetch and display records
    def load_records(start_date=None, end_date=None):

        for item in table.get_children():
            table.delete(item)

        connection = None
        cursor = None

        try:
            connection = connect_db()

            if connection is None:
                messagebox.showerror(
                    "Database Error",
                    "Unable to connect to database",
                    parent=window
                )
                return

            cursor = connection.cursor()

            if start_date and end_date:
                query = """
                SELECT * FROM water_usage
                WHERE usage_date BETWEEN %s AND %s
                ORDER BY usage_date DESC
                """
                cursor.execute(query, (start_date, end_date))

            else:
                query = """
                SELECT * FROM water_usage
                ORDER BY usage_date DESC
                """
                cursor.execute(query)

            records = cursor.fetchall()

            for record in records:
                table.insert("", tk.END, values=record)

            if not records:
                messagebox.showinfo(
                    "Information",
                    "No water usage records found.",
                    parent=window
                )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                str(error),
                parent=window
            )

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()

    # Filter Records
    def filter_records():

        start_date = start_date_entry.get().strip()
        end_date = end_date_entry.get().strip()

        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            end = datetime.strptime(end_date, "%Y-%m-%d").date()

            if start > end:
                messagebox.showerror(
                    "Invalid Date",
                    "Start date cannot be after end date.",
                    parent=window
                )
                return

            load_records(start, end)

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Please enter dates in YYYY-MM-DD format.",
                parent=window
            )

    # Filter Button
    filter_button = tk.Button(
        filter_frame,
        text="Filter",
        font=("Arial", 10, "bold"),
        bg="#123B50",
        fg="white",
        command=filter_records
    )
    filter_button.grid(row=0, column=4, padx=10)

    # Show All Records Button
    show_all_button = tk.Button(
        filter_frame,
        text="Show All",
        font=("Arial", 10, "bold"),
        bg="#123B50",
        fg="white",
        command=lambda: load_records()
    )
    show_all_button.grid(row=0, column=5, padx=10)

    # Load all records when window opens
    load_records()
