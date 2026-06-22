import sys
from parser import read_log_file
from stats import count_severity
from ai.analyzer_ai import run_ai_analysis

def print_report(counter):
    print("===== LOG ANALYSIS =====\n")
    print(f"ERROR: {counter.get('ERROR', 0)}")
    print(f"WARNING: {counter.get('WARNING', 0)}")
    print(f"INFO: {counter.get('INFO', 0)}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python analyzer.py <log_file>")
        return

    path = sys.argv[1]

    lines = read_log_file(path)
    stats = count_severity(lines)

    print_report(stats)

    print("\n===== AI ANALYSIS =====\n")
    ai_result = run_ai_analysis(lines, stats)
    print(ai_result)

if __name__ == "__main__":
    main()