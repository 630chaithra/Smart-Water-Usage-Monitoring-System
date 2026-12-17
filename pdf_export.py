
from database import connect_db
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from tkinter import messagebox, filedialog


def export_to_pdf():

    connection = connect_db()

    if connection is None:
        messagebox.showerror("Error", "Database connection failed!")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT id, user_name, usage_date,
               water_used, location, notes
        FROM water_usage
        ORDER BY usage_date DESC
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            messagebox.showinfo("Information", "No records found!")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")],
            initialfile="water_usage_report.pdf"
        )

        if not file_path:
            return

        document = SimpleDocTemplate(
            file_path,
            pagesize=landscape(A4)
        )

        styles = getSampleStyleSheet()
        elements = []

        elements.append(
            Paragraph("Smart Water Usage Monitoring Report",
                      styles["Title"])
        )

        elements.append(Spacer(1, 20))

        data = [[
            "ID", "User Name", "Usage Date",
            "Water Used", "Location", "Notes"
        ]]

        for record in records:
            data.append([str(value or "") for value in record])

        total = sum(float(record[3]) for record in records)

        data.append(["", "", "Total", f"{total:.2f} Litres", "", ""])

        table = Table(data, repeatRows=1)

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#123B50")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("BACKGROUND", (0, 1), (-1, -2), colors.whitesmoke),
            ("BACKGROUND", (0, -1), (-1, -1), colors.lightblue),
            ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ]))

        elements.append(table)

        document.build(elements)

        messagebox.showinfo(
            "Success",
            "PDF report generated successfully!"
        )

    except Exception as error:
        messagebox.showerror("Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
