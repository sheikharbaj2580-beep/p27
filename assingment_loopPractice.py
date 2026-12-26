# The weather of a city is recorded for 7 days. Enter `R` for a rainy day and `N` for a dry day.
# Write a program to find the total number of rainy days and dry days.
# **Sample input:** R N N R R N R
# **Sample output:** Rainy = 4, Dry = 3


rainy_day = 0
dry_day = 0

for i in range(1,8):
    while True:
        weather = input(f"enter the weather of city for day {i} in R or N ") .upper()
        if weather == "R":
            rainy_day += 1
            break
        elif weather == "N":
            dry_day += 1
            break
        else :
            print("invalid weather ! please enter weather in R or N :")

print(f"total rainy days is : {rainy_day}")
print(f"total dry day is : {dry_day}")







# A teacher enters the marks of 10 students. A student who scores 40 or more passes.
# Write a program to find how many students passed and how many failed.
# **Sample input:** 35 78 40 22 90 55 39 41 60 28
# **Sample output:** Passed = 6, Failed = 4

# passed_student = 0
# failed_student = 0

# for i in range(1, 11):
#     marks = int(input(f"enter the marks for student {i} out of 100 :-"))
#     if 100 >= marks >= 40 :
#         passed_student += 1
#     else:
#         failed_student += 1
# print(f"total passed student : {passed_student}")
# print(f"total failed student : {failed_student}")




### Q3. Daily Steps Tracker
# A person records their steps for 7 days.
# Write a program to find:
# - The total steps
# - The lowest steps recorded in a day
# - The number of days with 6000 or more steps
# **Sample input:** 5000 7200 6100 3000 8000 6000 4500
# **Sample output:** Total = 39800, Lowest = 3000, Goal days = 4


lowest_step = float('inf')
goal_days = 0 ##-->> the day with 6000 or more steps
total_steps = 0

for i in range(1,8):
    steps = int(input(f"enter the step of day {i} :-"))
    total_steps += steps

    if steps<lowest_step:
        lowest_step = steps
    if steps>=6000:
        goal_days += 1

print(f"total steps = {total_steps}")
print(f"lowest step in a day = {lowest_step}")
print(f"goal day = {goal_days}")





### Q4. Petrol Pump Sales
# At a petrol pump, the litres of petrol filled by each vehicle are entered.
# Entries continue until the user enters `-1`.
# Write a program to find:
# - The number of vehicles
# - The total litres of petrol sold
# - The number of vehicles that filled more than 20 litres
# **Sample input:** 10 25 30 5 20 -1
# **Sample output:** Vehicles = 5, Total = 90 litres, More than 20 litres = 2


total_vehicles = 0
total_petrol = 0
count = 0  ##-->>the numbers of vehicles that filled more than 20 liters 

while True:
    petrol = int(input("enter the liters of petrol filled by each vehicles :-"))
    if petrol == -1:
        break
    if petrol<0:
        print("invalid input! liters cannot be negative ")
        continue

    total_vehicles += 1
    total_petrol += petrol
    if petrol > 20:
        count += 1
print(f"total vehicles = {total_vehicles}")
print(f"total petrol = {total_petrol}")
print(f"numbers of vehicles that filled more than 20 liters = {count}")







### Q5. Quiz Result
# A quiz has 10 questions. For each question, enter `C` for Correct or `W` for Wrong.
# Calculate the percentage and display whether the student passes (60% or more) or fails.
# **Sample input:** C W C C W C C C W C
# **Sample output:** Score = 70%, Pass

correct_count = 0
wrong_count = 0
for i in range(1,11):
    while True:
        answer = input(f"enter the answer of quiz {i} : enter 'C' for correct or 'W' for wrong :-").upper()
        if answer == "C":
            correct_count += 1
            break
        elif answer == "W":
            wrong_count += 1
            break
        else :
            print("invalid answer! please enter answer in C or W")
score = correct_count/10*100
if score >= 60:
    print(f"passed , score = {score}%")
else:
    print(f"failed , score = {score}%")




### Q6. Daily Water Intake Goal
# A person needs to drink 3000 ml of water in a day. Each time they drink,
# they enter the amount in ml. The loop continues until the total reaches 3000 ml or more.
# Write a program to find:
# - How many times they drank water
# - The total amount of water consumed
# - Print "Goal Achieved" at the end
# **Sample input:** 500 600 700 800 600
# **Sample output:** Times = 5, Total = 3200 ml, Goal Achieved


# drink_count = 0
# total_water = 0

# while True:
#     water = int(input("enter the amount of water you drink each time in ml :-"))
#     total_water += water
#     drink_count += 1
#     if total_water >= 3000:
#         break
# print(f"the total count of water drank = {drink_count} times")
# print(f"the total amount of water consumed = {total_water}ml")
# print("Goal Achieved")