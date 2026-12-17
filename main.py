from water_target import set_daily_target
import tkinter as tk
from tkinter import messagebox

# Import project modules
from water_usage import add_water_usage
from view_records import open_records_window
from analysis import open_analysis_window
from alerts import check_water_usage
from anomaly_detection import detect_anomalies
from excel_export import export_to_excel
from pdf_export import export_to_pdf
from dashboard_stats import (
    get_total_water_usage,
    get_water_usage_statistics,
    get_daily_water_usage,
    get_weekly_water_usage,
    get_monthly_water_usage
)
from graphical_dashboard import open_graphical_dashboard
from date_filter import open_date_filter
from datetime import datetime


# =====================================
# ADD WATER USAGE WINDOW
# =====================================

def open_add_usage():

    form = tk.Toplevel(root)
    form.title("Add Water Usage")
    form.geometry("500x600")
    form.configure(bg="#EAF4F4")

    heading = tk.Label(
        form,
        text="Add Water Usage Details",
        font=("Arial", 18, "bold"),
        bg="#EAF4F4"
    )
    heading.pack(pady=20)

    tk.Label(form, text="User Name:", bg="#EAF4F4").pack()
    name_entry = tk.Entry(form, width=35)
    name_entry.pack(pady=5)

    tk.Label(
        form,
        text="Usage Date (YYYY-MM-DD):",
        bg="#EAF4F4"
    ).pack()

    date_entry = tk.Entry(form, width=35)
    date_entry.pack(pady=5)

    tk.Label(
        form,
        text="Water Used (Litres):",
        bg="#EAF4F4"
    ).pack()

    water_entry = tk.Entry(form, width=35)
    water_entry.pack(pady=5)

    tk.Label(form, text="Location:", bg="#EAF4F4").pack()
    location_entry = tk.Entry(form, width=35)
    location_entry.pack(pady=5)

    tk.Label(form, text="Notes:", bg="#EAF4F4").pack()
    notes_entry = tk.Entry(form, width=35)
    notes_entry.pack(pady=5)

    def submit_usage():

        name = name_entry.get().strip()
        usage_date = date_entry.get().strip()
        water_used = water_entry.get().strip()
        location = location_entry.get().strip()
        notes = notes_entry.get().strip()

        if not name or not usage_date or not water_used or not location:
            messagebox.showerror(
                "Error",
                "Please fill all required fields",
                parent=form
            )
            return

        try:
            datetime.strptime(usage_date, "%Y-%m-%d")
            water_used = float(water_used)

            if water_used <= 0:
                messagebox.showerror(
                    "Error",
                    "Enter water usage greater than zero",
                    parent=form
                )
                return

            add_water_usage(
                name,
                usage_date,
                water_used,
                location,
                notes
            )

            messagebox.showinfo(
                "Success",
                "Water usage saved successfully!",
                parent=form
            )

            form.destroy()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid date (YYYY-MM-DD) and water quantity.",
                parent=form
                )
    

    submit_button = tk.Button(
        form,
        text="Submit",
        font=("Arial", 12),
        width=20,
        command=submit_usage
    )
    submit_button.pack(pady=15)


# =====================================
# MAIN DASHBOARD
# =====================================

root = tk.Tk()

root.title("Smart Water Usage Monitoring System")
root.geometry("900x800")
root.configure(bg="#EAF4F4")


# Dashboard Heading
heading = tk.Label(
    root,
    text="Smart Water Usage Monitoring System",
    font=("Arial", 22, "bold"),
    bg="#EAF4F4",
    fg="#123B50"
)
heading.pack(pady=25)


# Welcome Message
welcome = tk.Label(
    root,
    text="Monitor and Manage Your Daily Water Consumption",
    font=("Arial", 13),
    bg="#EAF4F4",
    fg="#333333"
)
welcome.pack(pady=10)


# =====================================
# TOTAL WATER CONSUMPTION
# =====================================

total_water = get_total_water_usage()

total_label = tk.Label(
    root,
    text=f"Total Water Consumption: {total_water:.2f} Litres",
    font=("Arial", 15, "bold"),
    bg="#EAF4F4",
    fg="#123B50"
)
total_label.pack(pady=15)

# =====================================
#
# =====================================
# WATER USAGE STATISTICS
# =====================================

total_records, average_usage, highest_usage = get_water_usage_statistics()

stats_label = tk.Label(
    root,
    text=(
        f"Total Records: {total_records}\n"
        f"Average Consumption: {average_usage:.2f} Litres\n"
        f"Highest Consumption: {highest_usage:.2f} Litres"
    ),
    font=("Arial", 13, "bold"),
    bg="#EAF4F4",
    fg="#123B50",
    justify="center"
)

stats_label.pack(pady=10)


# =====================================
# REFRESH DASHBOARD FUNCTION
# =====================================

def refresh_dashboard():

    # Update total water consumption
    total_water = get_total_water_usage()

    total_label.config(
        text=f"Total Water Consumption: {total_water:.2f} Litres"
    )

    # Update water usage statistics
    total_records, average_usage, highest_usage = get_water_usage_statistics()

    stats_label.config(
        text=(
            f"Total Records: {total_records}\n"
            f"Average Consumption: {average_usage:.2f} Litres\n"
            f"Highest Consumption: {highest_usage:.2f} Litres"
        )
    )

    messagebox.showinfo(
        "Updated",
        "Dashboard statistics refreshed successfully!"
    )


# =====================================
# REFRESH DASHBOARD BUTTON
# =====================================

refresh_button = tk.Button(
    root,
    text="Refresh Dashboard",
    font=("Arial", 12, "bold"),
    width=25,
    bg="#123B50",
    fg="white",
    command=refresh_dashboard
)

refresh_button.pack(pady=10)

# =====================================
# DASHBOARD BUTTONS
# =====================================

# Button 1: Add Water Usage
add_button = tk.Button(
    root,
    text="Add Water Usage",
    font=("Arial", 12),
    width=25,
    command=open_add_usage
)
add_button.pack(pady=8)


# Button 2: View Water Records
view_button = tk.Button(
    root,
    text="View Water Records",
    font=("Arial", 12),
    width=25,
    command=open_records_window
)
view_button.pack(pady=8)


# Button 3: Usage Analysis
analysis_button = tk.Button(
    root,
    text="Usage Analysis",
    font=("Arial", 12),
    width=25,
    command=open_analysis_window
)
analysis_button.pack(pady=8)


# Button 4: Anomaly Detection
anomaly_button = tk.Button(
    root,
    text="Leakage / Anomaly Detection",
    font=("Arial", 12),
    width=25,
    command=detect_anomalies
)
anomaly_button.pack(pady=8)


# Button 5: Water Usage Alerts
alerts_button = tk.Button(
    root,
    text="Water Usage Alerts",
    font=("Arial", 12),
    width=25,
    command=check_water_usage
)
alerts_button.pack(pady=8)


# Button 6: Export Excel Report
excel_button = tk.Button(
    root,
    text="Export Excel Report",
    font=("Arial", 12),
    width=25,
    command=export_to_excel
)
excel_button.pack(pady=8)


# Button 7: Export PDF Report
pdf_button = tk.Button(
    root,
    text="Export PDF Report",
    font=("Arial", 12),
    width=25,
    command=export_to_pdf
)
pdf_button.pack(pady=8)
# Button 8: Graphical Dashboard

graph_button = tk.Button(
    root,
    text="Graphical Dashboard",
    font=("Arial", 12),
    width=25,
    command=open_graphical_dashboard
)
graph_button.pack(pady=8)
# Button: Set Daily Water Target
target_button = tk.Button(
    root,
    text="Set Daily Water Target",
    font=("Arial", 12),
    width=25,
    command=set_daily_target
)
target_button.pack(pady=8)
# Button: Date-wise Water Usage Filter
date_filter_button = tk.Button(
    root,
    text="Date-wise Water Usage Filter",
    font=("Arial", 12),
    width=25,
    command=open_date_filter
)
date_filter_button.pack(pady=8)


# Button 8: Exit
exit_button = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12),
    width=25,
    command=root.destroy
)
exit_button.pack(pady=8)


# =====================================
# RUN APPLICATION
# =====================================

root.mainloop()
