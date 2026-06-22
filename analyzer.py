import argparse
import json
from parser import read_log_file
from stats import count_severity
from ai.analyzer_ai import run_ai_analysis

def print_report(counter):
    print("\n===== LOG ANALYSIS =====\n")
    print(f"ERROR: {counter.get('ERROR', 0)}")
    print(f"WARNING: {counter.get('WARNING', 0)}")
    print(f"INFO: {counter.get('INFO', 0)}")

def print_json(counter, ai_result):
    import json

    data = {
        "stats": counter,
        "ai_analysis": ai_result
    }

    print(json.dumps(data, indent=2, ensure_ascii=False))

def main():
    parser = argparse.ArgumentParser(description="Log AI Analyzer")

    parser.add_argument("--file", required=True, help="Path to log file")
    parser.add_argument("--json", action="store_true", help="Output in JSON format")
    parser.add_argument("--verbose", action="store_true", help="Verbose output")
    parser.add_argument("--output", help="Save report to JSON file")
    args = parser.parse_args()

    lines = read_log_file(args.file)
    stats = count_severity(lines)

    ai_result = run_ai_analysis(lines, stats)

    if args.output:
        report = {
            "stats": stats,
            "analysis": ai_result
        }

        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        print(f"Report saved to {args.output}")
        return

    if args.json:
        print_json(stats, ai_result)
    else:
        print_report(stats)

        print("\n===== AI ANALYSIS =====\n")
        print(ai_result)

        if args.verbose:
            print("\n===== RAW LOGS =====\n")
            for line in lines:
                print(line.strip())

if __name__ == "__main__":
    main()




