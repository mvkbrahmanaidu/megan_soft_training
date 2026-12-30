import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0].append(99)

print(a)  
print(b) 

import copy

cart = [["shirt", 500], ["shoes", 1000]]
offer_cart = copy.deepcopy(cart)

offer_cart[0][1] = 400

print(cart)
print(offer_cart)

#dict

a = {"name": "Ravi", "marks": [80, 90]}
b = copy.deepcopy(a)
b["marks"].append(100)

print(a) 
print(b)  



student = {"name": "Ravi", "subjects": ["Maths", "Science"]}
new_student = copy.deepcopy(student)

new_student["name"] = "Kiran"
new_student["subjects"].append("English")

print(student)
print(new_student)

#set


a = {1, 2, 3}
b = copy.deepcopy(a)
b.add(4)

print(a)
print(b)
import copy

team_skills = {"Python", "SQL"}
new_team = copy.deepcopy(team_skills)

new_team.add("Excel")

print(team_skills)
print(new_team)  



