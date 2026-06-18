import subprocess
from datetime import datetime


REPORT_FILE = "software_inventory_report.txt"


def get_installed_programs():
    command = [
        "powershell",
        "-Command",
        "Get-ItemProperty HKLM:\\Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*, "
        "HKLM:\\Software\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\* "
        "| Select-Object DisplayName, DisplayVersion, Publisher "
        "| Where-Object {$_.DisplayName -ne $null} "
        "| Sort-Object DisplayName"
    ]

    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout


def save_report(programs):
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("SOFTWARE INVENTORY REPORT\n")
        file.write("=========================\n")
        file.write(f"Generated: {datetime.now()}\n\n")
        file.write(programs)

    print(f"Report saved to: {REPORT_FILE}")


def main():
    print("=== SOFTWARE INVENTORY SCANNER ===")
    print("Scanning installed programs...")

    programs = get_installed_programs()

    if programs.strip():
        print("Scan completed.")
        save_report(programs)
    else:
        print("No programs found or scan failed.")


if __name__ == "__main__":
    main()