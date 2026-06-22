from collections import Counter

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