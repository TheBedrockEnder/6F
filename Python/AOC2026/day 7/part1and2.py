from pathlib import Path

from z3 import Real, Solver

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day7input.txt"

s = Solver()
xPos = {}
yPos = {}


def makePoint(name):
    if name not in xPos:
        xPos[name] = Real(name + "_x")
        yPos[name] = Real(name + "_y")


with open(file_path, "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        name = parts[0]
        makePoint(name)

        if parts[2] == "at":
            px, py = parts[3].split(",")
            s.add(xPos[name] == int(px))
            s.add(yPos[name] == int(py))

        elif parts[3] == "from":
            dx, dy = parts[2].split(",")
            other = parts[4]
            makePoint(other)
            s.add(xPos[name] == xPos[other] + int(dx))
            s.add(yPos[name] == yPos[other] + int(dy))

        elif parts[2] == "between":
            a = parts[3]
            b = parts[5]
            makePoint(a)
            makePoint(b)
            s.add(2 * xPos[name] == xPos[a] + xPos[b])
            s.add(2 * yPos[name] == yPos[a] + yPos[b])


s.check()
m = s.model()
print(f"{m[xPos['SHOVEL']]},{m[yPos['SHOVEL']]}")
print(f"{m[xPos['X']]},{m[yPos['X']]}")

"""""
for i in list(xPos.keys())[:5]:
    print(i, m[xPos[i]], m[yPos[i]])
"""""
