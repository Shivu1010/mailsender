#!/usr/bin/env python
"""
Sample script to create a test Excel file for upload testing.
Run this to generate a sample Excel file with test recipients.
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path

def create_sample_excel():
    """Create a sample Excel file with test recipients."""
    
    # Create workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Recipients"
    
    # Add header row
    headers = ["name", "email"]
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="667EEA", end_color="667EEA", fill_type="solid")
    
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Add sample data
    sample_recipients = [
        ("John Doe", "john.doe@example.com"),
        ("Jane Smith", "jane.smith@example.com"),
        ("Bob Johnson", "bob.johnson@example.com"),
        ("Alice Williams", "alice.williams@example.com"),
        ("Charlie Brown", "charlie.brown@example.com"),
        ("Diana Davis", "diana.davis@example.com"),
        ("Eve Miller", "eve.miller@example.com"),
        ("Frank Wilson", "frank.wilson@example.com"),
    ]
    
    for row, (name, email) in enumerate(sample_recipients, 2):
        ws.cell(row=row, column=1).value = name
        ws.cell(row=row, column=2).value = email
    
    # Adjust column widths
    ws.column_dimensions['A'].width = 20
    ws.column_dimensions['B'].width = 30
    
    # Save file
    output_path = Path(__file__).parent / "sample_recipients.xlsx"
    wb.save(output_path)
    print(f"✓ Sample Excel file created: {output_path}")
    print(f"  Total recipients: {len(sample_recipients)}")
    print(f"\n  You can now upload this file in the application!")

if __name__ == "__main__":
    create_sample_excel()
