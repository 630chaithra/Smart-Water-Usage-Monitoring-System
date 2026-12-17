
import tkinter as tk
from tkinter import messagebox

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from dashboard_stats import (
    get_daily_water_usage,
    get_weekly_water_usage,
    get_monthly_water_usage
)


def open_graphical_dashboard():

    window = tk.Toplevel()
    window.title("Water Usage Graphical Dashboard")
    window.geometry("1100x800")
    window.configure(bg="#EAF4F4")

    heading = tk.Label(
        window,
        text="Water Usage Graphical Dashboard",
        font=("Arial", 20, "bold"),
        bg="#EAF4F4",
        fg="#123B50"
    )
    heading.pack(pady=15)

    # Create chart figure
    figure, axes = plt.subplots(3, 1, figsize=(10, 12))

    # Daily Water Usage Chart
    daily_records = get_daily_water_usage()

    if daily_records:
        daily_dates = [str(record[0]) for record in daily_records]
        daily_values = [float(record[1]) for record in daily_records]

        axes[0].plot(
            daily_dates,
            daily_values,
            marker="o"
        )
        axes[0].set_title("Daily Water Consumption")
        axes[0].set_ylabel("Litres")
        axes[0].tick_params(axis="x", rotation=30)
        axes[0].grid(True)
    else:
        axes[0].set_title("No Daily Water Usage Data")

    # Weekly Water Usage Chart
    weekly_records = get_weekly_water_usage()

    if weekly_records:
        weekly_labels = [str(record[0]) for record in weekly_records]
        weekly_values = [float(record[1]) for record in weekly_records]

        axes[1].bar(weekly_labels, weekly_values)
        axes[1].set_title("Weekly Water Consumption")
        axes[1].set_ylabel("Litres")
        axes[1].grid(axis="y")
    else:
        axes[1].set_title("No Weekly Water Usage Data")

    # Monthly Water Usage Chart
    monthly_records = get_monthly_water_usage()

    if monthly_records:
        monthly_labels = [str(record[0]) for record in monthly_records]
        monthly_values = [float(record[1]) for record in monthly_records]

        axes[2].bar(monthly_labels, monthly_values)
        axes[2].set_title("Monthly Water Consumption")
        axes[2].set_ylabel("Litres")
        axes[2].grid(axis="y")
    else:
        axes[2].set_title("No Monthly Water Usage Data")

    figure.tight_layout()

    # Display charts inside Tkinter window
    canvas = FigureCanvasTkAgg(figure, master=window)
    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    # Close chart resources when window closes
    def close_dashboard():
        plt.close(figure)
        window.destroy()

    window.protocol("WM_DELETE_WINDOW", close_dashboard)
