# exercise_3.py  --  Day 3: a robot's STATE changing over time

robot = {
    "battery": 100,
    "steps":   0,
}

actions = ["walk", "walk", "walk", "walk"]

for action in actions:
    robot["battery"] = robot["battery"] - 30
    robot["steps"] += 1
    print(f"battery: {robot['battery']}%")
    if robot["battery"] < 20:
        print("!! LOW BATTERY !!")
print(f"Total steps taken: {robot['steps']}")
