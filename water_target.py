
import tkinter as tk
from tkinter import messagebox
from database import connect_db


def set_daily_target():

    window = tk.Toplevel()
    window.title("Set Daily Water Target")
    window.geometry("400x320")
    window.configure(bg="#EAF4F4")

    tk.Label(
        window,
        text="Set Daily Water Usage Target",
        font=("Arial", 16, "bold"),
        bg="#EAF4F4"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Daily Target (Litres):",
        font=("Arial", 11),
        bg="#EAF4F4"
    ).pack()

    target_entry = tk.Entry(window, font=("Arial", 12))
    target_entry.pack(pady=10)

    # Save Daily Target
    def save_target():

        try:
            target = float(target_entry.get())

            if target <= 0:
                messagebox.showerror(
                    "Invalid Target",
                    "Enter a value greater than zero.",
                    parent=window
                )
                return

            connection = connect_db()

            if connection is None:
                messagebox.showerror(
                    "Database Error",
                    "Unable to connect to database.",
                    parent=window
                )
                return

            cursor = None

            try:
                cursor = connection.cursor()

                cursor.execute("DELETE FROM water_targets")

                cursor.execute(
                    "INSERT INTO water_targets (daily_target) VALUES (%s)",
                    (target,)
                )

                connection.commit()

                messagebox.showinfo(
                    "Success",
                    "Daily water target saved successfully!",
                    parent=window
                )

                window.destroy()

            finally:
                if cursor:
                    cursor.close()
                connection.close()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number.",
                parent=window
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error),
                parent=window
            )

    # Check Daily Target
    def check_daily_target():

        connection = connect_db()

        if connection is None:
            messagebox.showerror(
                "Database Error",
                "Unable to connect to database.",
                parent=window
            )
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT COALESCE(SUM(water_used), 0)
                FROM water_usage
                WHERE usage_date = CURDATE()
            """)

            today_usage = cursor.fetchone()[0]

            cursor.execute("""
                SELECT daily_target
                FROM water_targets
                ORDER BY id DESC
                LIMIT 1
            """)

            result = cursor.fetchone()

            if result is None:
                messagebox.showwarning(
                    "Target Not Set",
                    "Please set your daily water target first.",
                    parent=window
                )
                return

            daily_target = float(result[0])
            today_usage = float(today_usage)

            remaining = daily_target - today_usage

            if today_usage > daily_target:
                status = (
                    f"Daily target exceeded!\n"
                    f"Excess usage: {today_usage - daily_target:.2f} litres"
                )
            else:
                status = (
                    f"Within daily target!\n"
                    f"Remaining: {remaining:.2f} litres"
                )

            messagebox.showinfo(
                "Daily Water Usage Monitoring",
                f"Today's Usage: {today_usage:.2f} litres\n"
                f"Daily Target: {daily_target:.2f} litres\n\n"
                f"{status}",
                parent=window
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error),
                parent=window
            )

        finally:
            if cursor:
                cursor.close()
            connection.close()

    tk.Button(
        window,
        text="Save Target",
        font=("Arial", 11, "bold"),
        bg="#123B50",
        fg="white",
        command=save_target
    ).pack(pady=10)

    tk.Button(
        window,
        text="Check Daily Usage",
        font=("Arial", 11, "bold"),
        command=check_daily_target
    ).pack(pady=10)
