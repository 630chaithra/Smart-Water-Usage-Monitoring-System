
import tkinter as tk
from tkinter import messagebox

import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

from database import connect_db


# =====================================
# USAGE ANALYSIS WINDOW
# =====================================

def open_analysis_window():

    window = tk.Toplevel()
    window.title("Water Usage Analysis")
    window.geometry("600x600")
    window.configure(bg="#EAF4F4")

    heading = tk.Label(
        window,
        text="Water Usage Analysis",
        font=("Arial", 20, "bold"),
        bg="#EAF4F4",
        fg="#123B50"
    )
    heading.pack(pady=25)

    # Overall Summary Button
    tk.Button(
        window,
        text="Overall Water Usage Summary",
        font=("Arial", 12),
        width=32,
        command=analyze_water_usage
    ).pack(pady=8)

    # Daily Analysis Button
    tk.Button(
        window,
        text="Daily Water Usage Analysis",
        font=("Arial", 12),
        width=32,
        command=daily_usage_analysis
    ).pack(pady=8)

    # Weekly Analysis Button
    tk.Button(
        window,
        text="Weekly Water Usage Analysis",
        font=("Arial", 12),
        width=32,
        command=weekly_usage_analysis
    ).pack(pady=8)

    # Monthly Analysis Button
    tk.Button(
        window,
        text="Monthly Water Usage Analysis",
        font=("Arial", 12),
        width=32,
        command=monthly_usage_analysis
    ).pack(pady=8)

    # Daily Chart Button
    tk.Button(
        window,
        text="Daily Usage Chart",
        font=("Arial", 12),
        width=32,
        command=daily_usage_chart
    ).pack(pady=8)

    # Weekly Chart Button
    tk.Button(
        window,
        text="Weekly Usage Chart",
        font=("Arial", 12),
        width=32,
        command=weekly_usage_chart
    ).pack(pady=8)

    # Monthly Chart Button
    tk.Button(
        window,
        text="Monthly Usage Chart",
        font=("Arial", 12),
        width=32,
        command=monthly_usage_chart
    ).pack(pady=8)


# =====================================
# OVERALL WATER USAGE ANALYSIS
# =====================================

def analyze_water_usage():

    connection = None
    cursor = None

    try:
        connection = connect_db()

        if connection is None:
            messagebox.showerror(
                "Database Error",
                "Unable to connect to database"
            )
            return

        cursor = connection.cursor()

        query = """
        SELECT
            SUM(water_used),
            AVG(water_used),
            MAX(water_used),
            MIN(water_used)
        FROM water_usage
        """

        cursor.execute(query)
        result = cursor.fetchone()

        if result[0] is None:
            messagebox.showinfo(
                "Information",
                "No water usage records found."
            )
            return

        summary = (
            f"Total Consumption: {result[0]} Litres\n"
            f"Average Consumption: {round(result[1], 2)} Litres\n"
            f"Highest Consumption: {result[2]} Litres\n"
            f"Lowest Consumption: {result[3]} Litres"
        )

        messagebox.showinfo("Water Usage Summary", summary)

    except Exception as error:
        messagebox.showerror("Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# =====================================
# DAILY WATER USAGE ANALYSIS
# =====================================

def daily_usage_analysis():

    connection = None
    cursor = None

    try:
        connection = connect_db()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        cursor = connection.cursor()

        query = """
        SELECT usage_date, SUM(water_used)
        FROM water_usage
        GROUP BY usage_date
        ORDER BY usage_date DESC
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            messagebox.showinfo("Information", "No records found")
            return

        result = "\n".join(
            f"{record[0]} - {record[1]} Litres"
            for record in records
        )

        messagebox.showinfo("Daily Water Usage", result)

    except Exception as error:
        messagebox.showerror("Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# =====================================
# WEEKLY WATER USAGE ANALYSIS
# =====================================

def weekly_usage_analysis():

    connection = None
    cursor = None

    try:
        connection = connect_db()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        cursor = connection.cursor()

        query = """
        SELECT YEARWEEK(usage_date), SUM(water_used)
        FROM water_usage
        GROUP BY YEARWEEK(usage_date)
        ORDER BY YEARWEEK(usage_date) DESC
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            messagebox.showinfo("Information", "No records found")
            return

        result = "\n".join(
            f"Week: {record[0]} - {record[1]} Litres"
            for record in records
        )

        messagebox.showinfo("Weekly Water Usage", result)

    except Exception as error:
        messagebox.showerror("Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# =====================================
# MONTHLY WATER USAGE ANALYSIS
# =====================================

def monthly_usage_analysis():

    connection = None
    cursor = None

    try:
        connection = connect_db()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        cursor = connection.cursor()

        query = """
        SELECT YEAR(usage_date), MONTH(usage_date),
               SUM(water_used)
        FROM water_usage
        GROUP BY YEAR(usage_date), MONTH(usage_date)
        ORDER BY YEAR(usage_date) DESC, MONTH(usage_date) DESC
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            messagebox.showinfo("Information", "No records found")
            return

        result = "\n".join(
            f"Year: {record[0]}, Month: {record[1]} - "
            f"{record[2]} Litres"
            for record in records
        )

        messagebox.showinfo("Monthly Water Usage", result)

    except Exception as error:
        messagebox.showerror("Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# =====================================
# DAILY USAGE CHART
# =====================================

def daily_usage_chart():

    connection = None
    cursor = None

    try:
        connection = connect_db()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        cursor = connection.cursor()

        query = """
        SELECT usage_date, SUM(water_used)
        FROM water_usage
        GROUP BY usage_date
        ORDER BY usage_date
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            messagebox.showinfo("Information", "No records found")
            return

        dates = [str(record[0]) for record in records]
        usage = [record[1] for record in records]

        plt.figure(figsize=(8, 5))
        plt.bar(dates, usage)

        plt.title("Daily Water Consumption")
        plt.xlabel("Date")
        plt.ylabel("Water Used (Litres)")
        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.show()

    except Exception as error:
        messagebox.showerror("Chart Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# =====================================
# WEEKLY USAGE CHART
# =====================================

def weekly_usage_chart():

    connection = None
    cursor = None

    try:
        connection = connect_db()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        cursor = connection.cursor()

        query = """
        SELECT YEARWEEK(usage_date), SUM(water_used)
        FROM water_usage
        GROUP BY YEARWEEK(usage_date)
        ORDER BY YEARWEEK(usage_date)
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            messagebox.showinfo("Information", "No records found")
            return

        weeks = [str(record[0]) for record in records]
        usage = [record[1] for record in records]

        plt.figure(figsize=(8, 5))
        plt.bar(weeks, usage)

        plt.title("Weekly Water Consumption")
        plt.xlabel("Year and Week")
        plt.ylabel("Water Used (Litres)")

        plt.tight_layout()
        plt.show()

    except Exception as error:
        messagebox.showerror("Chart Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# =====================================
# MONTHLY USAGE CHART
# =====================================

def monthly_usage_chart():

    connection = None
    cursor = None

    try:
        connection = connect_db()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        cursor = connection.cursor()

        query = """
        SELECT YEAR(usage_date), MONTH(usage_date),
               SUM(water_used)
        FROM water_usage
        GROUP BY YEAR(usage_date), MONTH(usage_date)
        ORDER BY YEAR(usage_date), MONTH(usage_date)
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            messagebox.showinfo("Information", "No records found")
            return

        months = [
            f"{record[0]}-{record[1]}"
            for record in records
        ]

        usage = [record[2] for record in records]

        plt.figure(figsize=(8, 5))
        plt.bar(months, usage)

        plt.title("Monthly Water Consumption")
        plt.xlabel("Year and Month")
        plt.ylabel("Water Used (Litres)")

        plt.tight_layout()
        plt.show()

    except Exception as error:
        messagebox.showerror("Chart Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()
