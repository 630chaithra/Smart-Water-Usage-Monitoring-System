
from database import connect_db
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from tkinter import messagebox, filedialog


def export_to_excel():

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
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")],
            initialfile="water_usage_report.xlsx"
        )

        if not file_path:
            return

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Water Usage Report"

        headers = [
            "ID", "User Name", "Usage Date",
            "Water Used (Litres)", "Location", "Notes"
        ]

        sheet.append(headers)

        for record in records:
            sheet.append(list(record))

        # Format headings
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                start_color="123B50",
                end_color="123B50",
                fill_type="solid"
            )
            cell.alignment = Alignment(horizontal="center")

        # Calculate total water usage
        total_row = sheet.max_row + 1

        sheet.cell(row=total_row, column=3, value="Total")
        sheet.cell(
            row=total_row,
            column=4,
            value=f"=SUM(D2:D{total_row - 1})"
        )

        sheet.cell(row=total_row, column=3).font = Font(bold=True)
        sheet.cell(row=total_row, column=4).font = Font(bold=True)

        # Adjust column widths
        for column in sheet.columns:
            max_length = max(
                len(str(cell.value or "")) for cell in column
            )
            sheet.column_dimensions[
                column[0].column_letter
            ].width = max_length + 5

        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = f"A1:F{total_row - 1}"

        workbook.save(file_path)

        messagebox.showinfo(
            "Success",
            f"Excel report generated successfully!\n{file_path}"
        )

    except Exception as error:
        messagebox.showerror("Error", str(error))

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
