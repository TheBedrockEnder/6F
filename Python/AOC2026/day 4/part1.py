from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day4input.txt"

total = 0

with open(file_path, "r") as file:
    for line in file:
        barcode = line.strip()

        found = False
        for L in range(1, len(barcode) + 1):
            pattern = list(barcode[:L])

            for i in range(len(barcode)):
                j = i % L
                if barcode[i] != "?" and pattern[j] == "?":
                    pattern[j] = barcode[i]

            match = True
            for i in range(len(barcode)):
                if pattern[i % L] != "?" and barcode[i] != "?" and pattern[i % L] != barcode[i]:
                    match = False
                    break

            if match:
                total += L
                found = True
                break

        if not found:
            total += len(barcode)

print(total)