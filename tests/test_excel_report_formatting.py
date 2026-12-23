from io import BytesIO

from openpyxl import Workbook, load_workbook

from app.services.excel_report_formatting import apply_professional_report_layout


def test_professional_report_layout_sets_rtl_table_and_single_page_print():
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "דוח בדיקה"
    sheet.append(["ספק", "סכום"])
    sheet.append(["ספק א", 125.5])
    sheet.append(["ספק ב", 250])

    apply_professional_report_layout(
        workbook,
        title="דוח בדיקה",
        column_widths=[28, 16],
        fit_height=1,
    )

    output = BytesIO()
    workbook.save(output)
    output.seek(0)
    exported = load_workbook(output)
    result = exported["דוח בדיקה"]

    assert result.sheet_view.rightToLeft is True
    assert result.sheet_view.showGridLines is False
    assert result.freeze_panes == "A2"
    assert result.auto_filter.ref == "A1:B3"
    assert result.print_area == "'דוח בדיקה'!$A$1:$B$3"
    assert result.page_setup.orientation == "landscape"
    assert result.page_setup.fitToWidth == 1
    assert result.page_setup.fitToHeight == 1
    assert result.sheet_properties.pageSetUpPr.fitToPage is True
    assert result.column_dimensions["A"].width == 28
    assert result["A1"].font.bold is True
    assert result["A1"].fill.fgColor.rgb.endswith("243B63")
    assert result["A2"].fill.fgColor.rgb.endswith("EAF0F8")


def test_professional_report_layout_can_keep_long_reports_readable():
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(["כותרת"])
    for index in range(120):
        sheet.append([f"רשומה {index}"])

    apply_professional_report_layout(workbook, fit_height=0)

    assert sheet.page_setup.fitToWidth == 1
    assert sheet.page_setup.fitToHeight == 0
    assert sheet.print_title_rows == "$1:$1"
