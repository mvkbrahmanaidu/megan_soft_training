# # 1. Reading 'for...else' as 'for...if_no_break'
# nums = [2, 4, 6, 8]
# for n in nums:
#     if n % 2 != 0:
#         print("Found odd:", n)
#         break
# else:
#     print("All even — loop finished without hitting break!")

    
# # 2. Never mutate a list while looping over it!
# items = [2, 2, 3, 4]
# for x in items:
#     if x % 2 == 0:
#         items.remove(x)
# print(items)




# balance = 5000
# withdraw = 6000

# if withdraw <= balance:
#     print("Money ivvachu")
# else:
#     print("Insufficient Balance!")


marks = 75
if marks >= 90:
    print("A Grade")
elif marks >= 70:
    print("B Grade")
else:
    print("C Grade")



# password = "12345"
# entered = "12345"

# if entered == password:
#     print("Login Success")
# else:
#     print("Wrong Password!")

signal = "red"
if signal == "red":
    print("Stop")
elif signal == "yellow":
    print("Ready")
else:
    print("Go")



for marks in [80, 30]:
    if marks >= 35:
        print(marks, "Pass")
    else:
        print(marks, "Fail")
    if marks >= 80:
        print("Grade A")
    else:
        print("Grade B")