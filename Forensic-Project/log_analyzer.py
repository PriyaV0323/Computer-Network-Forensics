import re
import os


def analyze_logs(file_path):
    if not os.path.isfile(file_path):
        print("Error: Log file not found.")
        return []

    suspicious_keywords = [
        "failed login",
        "unauthorized",
        "access denied",
        "multiple login failures"
    ]

    results = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if any(keyword in line.lower()
                       for keyword in suspicious_keywords):
                    results.append(
                        f"Line {line_number}: {line.strip()}"
                    )

        if not results:
            results.append("No matching suspicious entries found.")

        return results

    except OSError as error:
        print("Error:", error)
        return []
      
