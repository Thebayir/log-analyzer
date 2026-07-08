import re

import sys

def analyze_logs(file_path):
    error_count = 0
    warning_count = 0
    info_count = 0
    ip_counts = {}

    with open(file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1
            elif "WARNING" in line:
                warning_count += 1
            elif "INFO" in line:
                info_count += 1

            ip_match = re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line)

            if ip_match:
                ip = ip_match.group()
                ip_counts[ip] = ip_counts.get(ip, 0) + 1

    return error_count, warning_count, info_count, ip_counts


def find_most_active_ip(ip_counts):
    most_active_ip = ""
    highest_count = 0

    for ip, count in ip_counts.items():
        if count > highest_count:
            most_active_ip = ip
            highest_count = count

    return most_active_ip, highest_count


def print_summary(error_count, warning_count, info_count, most_active_ip, highest_count):
    print("=== Log Analyzer ===\n")
    print("Summary")
    print("-------")
    print(f"ERROR   : {error_count}")
    print(f"WARNING : {warning_count}")
    print(f"INFO    : {info_count}")

    print("\nMost Active IP")
    print("--------------")
    print(f"{most_active_ip} -> {highest_count} log entries")


def save_report(error_count, warning_count, info_count, most_active_ip, highest_count):
    with open("report.txt", "w") as report:
        report.write("=== Log Analyzer Report ===\n\n")
        report.write(f"ERROR   : {error_count}\n")
        report.write(f"WARNING : {warning_count}\n")
        report.write(f"INFO    : {info_count}\n\n")
        report.write(f"Most Active IP: {most_active_ip}\n")
        report.write(f"Log Entries: {highest_count}\n")



def main():
    if len(sys.argv) < 2:
        print("Usage: python3 log_analyzer.py <log_file>")
        return

    file_path = sys.argv[1]

    try:
        error_count, warning_count, info_count, ip_counts = analyze_logs(file_path)
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return

    most_active_ip, highest_count = find_most_active_ip(ip_counts)

    print_summary(error_count, warning_count, info_count, most_active_ip, highest_count)
    save_report(error_count, warning_count, info_count, most_active_ip, highest_count)

    print("\nReport saved as report.txt")


if __name__ == "__main__":
    main()