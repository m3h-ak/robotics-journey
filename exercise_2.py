# exercise_2.py  --  Day 2: teaching a robot to make DECISIONS

readings = [100, 45, 12, 3, 60]

for distance in readings:
    if distance < 10:
        print(f"{distance}cm: STOP! obstacle very close")
    elif distance < 50:
        print(f"{distance}cm: slow down")
    else:
        print(f"{distance}cm: full speed ahead")
