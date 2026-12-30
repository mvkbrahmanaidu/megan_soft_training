#lst
import copy
cart = [["shirt", 500], ["shoes", 1000]]
offer_cart = cart.copy()

offer_cart[0][1] = 400  # shirt price discount

print(cart)        
print(offer_cart) 

#dict

student = {"name": "Ravi", "subjects": ["Maths", "Science"]}
new_student = student.copy()

new_student["name"] = "Kiran"
new_student["subjects"].append("English")

print(student)      
print(new_student)  



employees = [{"name": "Ravi", "salary": 30000}]
backup = employees.copy()

backup[0]["salary"] = 50000

print(employees)  
print(backup) 



#set

team_skills = {"Python", "SQL"}
new_team = team_skills.copy()

new_team.add("Excel")

print(team_skills)  
print(new_team)    