"""Shared professional formatting for generated Excel reports."""
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

NAVY = "243B63"
PALE_BLUE = "EAF0F8"
WHITE = "FFFFFF"
GRID = "D7DFEA"


def apply_professional_report_layout(workbook, *, title=None, column_widths=None, fit_height=1):
    """Apply consistent Hebrew RTL styling and print setup to every worksheet."""
    thin = Side(style="thin", color=GRID)
    for sheet in workbook.worksheets:
        sheet.sheet_view.rightToLeft = True
        sheet.sheet_view.showGridLines = False
        sheet.sheet_properties.pageSetUpPr.fitToPage = True
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.paperSize = sheet.PAPERSIZE_A4
        sheet.page_setup.fitToWidth = 1
        sheet.page_setup.fitToHeight = fit_height
        sheet.page_margins.left = 0.25
        sheet.page_margins.right = 0.25
        sheet.page_margins.top = 0.45
        sheet.page_margins.bottom = 0.45
        sheet.page_margins.header = 0.2
        sheet.page_margins.footer = 0.2
        sheet.print_options.horizontalCentered = True
        if sheet.max_row and sheet.max_column:
            last_col = get_column_letter(sheet.max_column)
            sheet.print_area = f"A1:{last_col}{sheet.max_row}"
            sheet.auto_filter.ref = f"A1:{last_col}{sheet.max_row}"
            sheet.freeze_panes = "A2"
            sheet.print_title_rows = "1:1"
            sheet.row_dimensions[1].height = 30
            for cell in sheet[1]:
                cell.fill = PatternFill("solid", fgColor=NAVY)
                cell.font = Font(name="Aptos", size=10, bold=True, color=WHITE)
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
                cell.border = Border(bottom=Side(style="medium", color="172B4D"))
            for row_index in range(2, sheet.max_row + 1):
                sheet.row_dimensions[row_index].height = 22
                for cell in sheet[row_index]:
                    cell.font = Font(name="Aptos", size=9, color="243247")
                    cell.alignment = Alignment(horizontal="right" if isinstance(cell.value, str) else "center", vertical="center", wrap_text=True)
                    cell.border = Border(bottom=thin)
                    if row_index % 2 == 0:
                        cell.fill = PatternFill("solid", fgColor=PALE_BLUE)
            if column_widths and sheet == workbook.worksheets[0]:
                for index, width in enumerate(column_widths, start=1):
                    sheet.column_dimensions[get_column_letter(index)].width = width
            else:
                for column in sheet.columns:
                    letter = get_column_letter(column[0].column)
                    values = [len(str(cell.value or "")) for cell in column[:min(sheet.max_row, 150)]]
                    sheet.column_dimensions[letter].width = min(42, max(12, max(values or [12]) + 2))
        if title:
            sheet.oddHeader.center.text = f"&B{title}"
            sheet.oddHeader.center.size = 10
        sheet.oddFooter.right.text = "עמוד &P מתוך &N"
        sheet.oddFooter.left.text = "דוח מערכת SSOS"
