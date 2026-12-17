import os
import re
from collections import Counter
from datetime import datetime

# -------------------------------
# PROJECT: LOG FILE ERROR ARCHIVE
# -------------------------------
LOG_FILE = "server.log"
ARCHIVE_FILE = "error_archive.log"

# Terminal colors
RED = "\033[91m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"


# Function 1: Create sample server logs
def create_sample_logs():
    if not os.path.exists(LOG_FILE):
        sample_logs = [
            "INFO: Server started successfully",
            "INFO: User login successful",
            "WARNING: High memory usage detected",
            "ERROR: Database connection failed",
            "INFO: Request processed",
            "CRITICAL: Server CPU overload",
            "ERROR: File not found",
            "INFO: New user registered",
            "WARNING: Disk space running low",
            "FATAL: Server shutdown unexpectedly",
            "INFO: API request received",
            "ERROR: Authentication failed",
            "CRITICAL: Security breach detected",
            "INFO: Backup completed",
            "ERROR: Network timeout",
            "WARNING: Slow response time",
            "INFO: Server running normally",
            "CRITICAL: Database server unavailable",
            "ERROR: Invalid request received",
            "INFO: Connection established",
        ]
        with open(LOG_FILE, "w") as file:
            file.write("\n".join(sample_logs) + "\n")


# Function 2: Identify error severity
def identify_error(line):
    pattern = r"\b(CRITICAL|FATAL|ERROR|WARNING)\b"
    match = re.search(pattern, line, re.IGNORECASE)
    if match:
        return match.group(1).upper()
    return None


# Function 3: Read logs and archive matching entries
def archive_errors():
    severity_count = Counter()
    total_logs = 0
    archived_logs = 0

    print(f"\n{CYAN}{BOLD}LOG FILE ERROR ARCHIVE SYSTEM{RESET}")
    print("=" * 55)

    with open(LOG_FILE, "r") as log:
        lines = log.readlines()

    with open(ARCHIVE_FILE, "a") as archive:
        for line in lines:
            total_logs += 1
            severity = identify_error(line)
            if severity:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                archive.write(
                    f"[{timestamp}] {line}"
                    if line.endswith("\n")
                    else f"[{timestamp}] {line}\n"
                )
                severity_count[severity] += 1
                archived_logs += 1
                color = RED if severity in ["CRITICAL", "FATAL", "ERROR"] else YELLOW
                print(f"{color}[{severity}] {line.strip()}{RESET}")

    return total_logs, archived_logs, severity_count


# Function 4: Display visual analysis
def display_analysis(total, archived, counts):
    print("\n" + "=" * 55)
    print(f"{CYAN}{BOLD} VISUAL LOG ANALYSIS{RESET}")
    print("=" * 55)
    print(f"Total log entries  : {total}")
    print(f"Archived entries   : {archived}")
    print(f"Normal entries     : {total - archived}")

    print("\nSEVERITY DISTRIBUTION")
    print("-" * 55)

    severity_types = ["CRITICAL", "FATAL", "ERROR", "WARNING"]
    for severity in severity_types:
        count = counts.get(severity, 0)
        bar = "#" * count
        color = RED if severity in ["CRITICAL", "FATAL", "ERROR"] else YELLOW
        print(f"{severity:10} | {color}{bar}{RESET} {count}")

    # Calculate error percentage
    percentage = (archived / total) * 100 if total > 0 else 0

    print("\nERROR ANALYSIS")
    print("-" * 55)
    print(f"Error percentage   : {percentage:.2f}%")

    if archived > 0:
        print(f"{GREEN}Status: Matching logs archived successfully!{RESET}")
    else:
        print(f"{YELLOW}Status: No matching errors found.{RESET}")

    print("\nArchive saved to: ", ARCHIVE_FILE)
    print("=" * 55)


# Main function
def main():
    create_sample_logs()
    total, archived, counts = archive_errors()
    display_analysis(total, archived, counts)


if __name__ == "__main__":
    main()
