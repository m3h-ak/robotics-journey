# robot_state_demo.py -- a dictionary holds a robot's "state" (all its info)

robot = {
    "name":    "Wall-E",
    "battery": 87,
    "x":       0,
    "y":       0,
    "status":  "idle",
}

# Read values BY LABEL:
print(f"{robot['name']} is at ({robot['x']}, {robot['y']}) with {robot['battery']}% battery")

# Change values:
robot["status"] = "driving"
robot["x"] = 5
robot["battery"] = robot["battery"] - 10   # used 10% battery driving

print(f"Now {robot['name']} is {robot['status']}, at ({robot['x']}, {robot['y']}), battery {robot['battery']}%")
