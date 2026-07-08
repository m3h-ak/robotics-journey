# exercise_1.py  --  YOUR practice. Read the comments, then write code where it says.

# A robot walked these distances today (in meters):
walks = [3, 5, 2, 8, 1]

# ================== YOUR TASK ==================
# 1. Make a variable called  total  and start it at 0.
# 2. Use a for-each loop to go through each number in  walks
#    and ADD it to total.
# 3. After the loop, print the total.
#
# The correct answer is 19  (because 3+5+2+8+1 = 19).
# Write your code BELOW this line:
total=0
for walk in walks:
    total=total+walk

print(total)
