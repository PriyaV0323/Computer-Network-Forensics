from datetime import datetime


def generate_report():
    print("\n--- FORENSIC REPORT GENERATOR ---")

    investigator = input("Enter investigator name: ")
    findings = input("Enter investigation findings: ")

    report = f"""
====================================
     COMPUTER NETWORK FORENSICS
====================================

Investigator: {investigator}
Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Investigation Findings:
{findings}

------------------------------------
Report generated successfully.
====================================
"""

    try:
        with open("forensic_report.txt", "w", encoding="utf-8") as file:
            file.write(report)

        print("\nForensic report saved as forensic_report.txt")

    except OSError as error:
        print("Error generating report:", error)
