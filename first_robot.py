# first_robot.py
# Your very first Python program. It simulates a tiny robot on a grid.
# Read the comments (lines starting with #) top to bottom.

# --- 1. A variable. In Java: int x = 0;  In Python: no type, no semicolon. ---
x = 0
y = 0

# --- 2. A list (Java calls it an array). A to-do list of moves for our robot. ---
commands = ["up", "up", "right", "right", "right", "down"]

# --- 3. A function. In Java: void move(...) {}  In Python: def, and a colon. ---
#     Indentation (the spaces) replaces Java's { } braces. This matters a LOT.
def move(command, x, y):
    if command == "up":
        y = y + 1
    elif command == "down":       # elif = "else if"
        y = y - 1
    elif command == "right":
        x = x + 1
    elif command == "left":
        x = x - 1
    return x, y                   # Python can return two things at once!

# --- 4. A loop over the list. Java: for (String c : commands)  ---
print("Robot starting at (0, 0)")
for command in commands:
    x, y = move(command, x, y)
    # f-string: the f lets us drop variables right into the text with { }
    print(f"  did '{command}'  ->  now at ({x}, {y})")

print(f"Robot finished at ({x}, {y})")
