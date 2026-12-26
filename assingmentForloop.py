##An institution records the attendance status of a student for **7 consecutive days**. The status
##  is entered as P for Present and A for Absent.Write a program to determine the **total number
##  of days the student was present and absent**.

# P = 0
# A = 0
# for i in range(1,8):
#     while True:
#         status = input(f"enter the attendance status for day {i} in A or P :-").upper()
#         if status == "A":
#             A += 1
#             break
#         elif status == "P" :
#             P += 1
#             break
#         else :
#             print("invalid attendance status! please enter attendance status in A or P")

# print(f"total number of days the student was present : {P}")
# print(f"total number of days the student was absent : {A}")





##A factory inspects **10 products**. For each product, enter 1 if it passes inspection and 0 if it fails.
##Determine the **number of products that passed and failed** the inspection.


# passed_products = 0
# failed_products = 0
# for i in range(1, 11):

#     while True:
#         inspection_status = int(input( f"Enter inspection status for Product {i} (1 = Pass, 0 = Fail): " ))

#         if inspection_status == 1:
#             passed_products += 1
#             break

#         elif inspection_status == 0:
#             failed_products += 1
#             break

#         else:
#             print("Invalid input! Please enter 1 or 0.")

# print("\n===== Inspection Summary =====")
# print(f"Total Products Passed: {passed_products}")
# print(f"Total Products Failed: {failed_products}")







## **Q3. Monthly Savings Analysis**
## A person records the amount saved on **7 different days**.
## Write a program to calculate the **total savings** and determine how many days the savings were **greater than ₹500**.

# total_saving = 0
# count = 0

# for i in range(1, 8):
#     saving = int(input(f"enter the saving of day{i} :"))
#     total_saving += saving
#     if saving > 500:
#         count += 1
# print(f"total saving of 7 days is : {total_saving}")
# print(f"{count} days the saving were greater than 500")





## **Q4. Electricity Consumption**
## A household records its electricity consumption for **7 days**.
## Write a program to calculate the **total units consumed** and count how many days the consumption was **more than 10 units**.

# total_units = 0
# count = 0

# for i in range(1, 8):
#     unit = int(input(f"enter the electricity used on day {i} :"))
#     total_units += unit
#     if unit >10:
#         count += 1
# print(f"total electricity consumption for 7 days : {total_units}")
# print(f"{count} days cunsumption was more than 10 units")





## **Q5. Attendance Eligibility**
## A student has **10 classes**. For every class, enter P for Present and A for Absent.
## Calculate the student’s **attendance percentage** and display whether the student has **75% or more attendance**.

# present_count = 0
# absent_count = 0

# for i in range(1,11):
#     while True:
#         attendacne = input(f"enter attendance for day {i} in P or A :- ").upper()
#         if attendacne == "P":
#             present_count += 1
#             break
#         elif attendacne == "A":
#             absent_count += 1
#             break
#         else:
#             print("invalis attendance please enter the attendance in P or A :-")
# attendance_percentage = (present_count/10)*100
# print("====attendace summery====")
# print(f"student's attendance percentage is :-{attendance_percentage}%")
# if attendance_percentage >= 75:
#     print(f"student attendace is 75% or more")
# else :
#     print("student attendance is below 75%")






