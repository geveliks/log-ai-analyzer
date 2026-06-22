import sys
from collections import Counter

def read_log_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.readlines()

def count_severity(lines):
    counter = Counter()

    for line in lines:
        if line.startswith("ERROR"):
            counter["ERROR"] += 1
        elif line.startswith("WARNING"):
            counter["WARNING"] += 1
        elif line.startswith("INFO"):
            counter["INFO"] += 1

    return counter

def print_report(counter):
    print("===== LOG ANALYSIS =====\n")
    print(f"ERROR: {counter.get('ERROR', 0)}")
    print(f"WARNING: {counter.get('WARNING', 0)}")
    print(f"INFO: {counter.get('INFO', 0)}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python analyzer.py <log_file>")
        sys.exit(1)

    path = sys.argv[1]

    lines = read_log_file(path)
    stats = count_severity(lines)

    print_report(stats)

if __name__ == "__main__":
    main()