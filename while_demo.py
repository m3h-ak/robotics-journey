# while_demo.py
# A robot vacuum that keeps cleaning until its battery runs out.

battery = 100
step = 0

while battery > 0:
    step = step + 1
    battery = battery - 15          # each step of cleaning drains the battery
    print(f"Step {step}: cleaning... battery now at {battery}%")

print("Battery dead. Robot returns to dock.")
print(f"It cleaned for {step} steps total.")
