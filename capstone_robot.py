battery=100
position=0
steps_taken=0
commands = ["forward", "forward", "scan", "forward", "charge", "forward"]

for command in commands:
    if command=="forward":
        if battery<20:
            print("Warning! Low battery")
        else:
            position+=10
            battery-=15
            steps_taken+=1
            print(f"Position is: {position}, Steps taken are: {steps_taken}")
    elif command=="scan":
        print("Scanning surroundings...")
    elif command=="charge":
        battery=100
        print("Battery is charged")

print(f"Final position: {position}")
print(f"Final battery: {battery}")
print(f"Total steps taken: {steps_taken}")
