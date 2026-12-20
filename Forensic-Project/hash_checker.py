from hash_checker import calculate_hash
from log_analyzer import analyze_logs
from report_generator import generate_report


def main():
    print("\n================================")
    print(" COMPUTER NETWORK FORENSICS")
    print("================================")
    print("1. Calculate File Hash")
    print("2. Analyze Network Logs")
    print("3. Generate Forensic Report")
    print("4. Exit")

    while True:
        choice = input("\nEnter your choice: ")

        if choice == "1":
            file_path = input("Enter file path: ")
            result = calculate_hash(file_path)

            if result:
                print("SHA-256 Hash:", result)

        elif choice == "2":
            file_path = input("Enter log file path: ")
            results = analyze_logs(file_path)

            for item in results:
                print(item)

        elif choice == "3":
            generate_report()

        elif choice == "4":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
