import os

ENTRY = """Overdue chase list in one cell (Excel 365)
Paste in E2; E1 holds today as a real date. A=customer, B=due date, C=amount owed, rows 2:50:
=TEXTJOIN(", ",TRUE,UNIQUE(IF(($B$2:$B$50<$E$1)*($C$2:$C$50>0),$A$2:$A$50,"")))
Example, E1=2026-12-15:
Ana | 2026-12-01 | 120
Ben | 2026-12-20 | 80
Citra | 2026-11-28 | 0
Ana | 2026-12-05 | 60
Dodi | 2026-12-10 | 45
E2 returns: Ana, Dodi
Ben is not due yet, Citra already paid, and Ana's two late invoices name her once. Scanning 300 invoices and typing names becomes one paste-ready line for the reminder email.
When to use: every Monday, before sending payment reminders.
Check first: dates/amounts typed as text ("01/12", "$120") compare wrong, so store real dates/numbers and format as currency after; a blank due date counts as 0, so it looks overdue; invoices past row 50 are silently missed, so extend all three ranges together; "Ana " with a trailing space is a different name to UNIQUE, so trim names; a blank E1 means nobody is overdue."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
