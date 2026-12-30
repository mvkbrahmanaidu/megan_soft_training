#lambda arguments:expressions
x=lambda a:a*a
x(3)


add = lambda a, b: a + b
print(add(5, 3))  

# 1. Employee Salary Calculation
employees = [
    {"name": "mvk", "salary": 35000}, 
    {"name": "rahul", "salary": 40000},
    {"name": "mahesh", "salary": 50000}
]
annual_salaries = list(
    map(lambda emp: {
        "name": emp["name"], 
        "annual_salary": emp["salary"] * 12
    }, employees)
)
print("Annual Salaries: ")
for employee in annual_salaries:
    print(employee)





# Without lambda (verbose for a one-time rule)
def get_score(student):
    return student["score"]
students=[
    {"name": "Alice", "score": 90},
    {"name": "Bob", "score": 80},
    {"name": "Charlie", "score": 95}
]
print(sorted(students, key=get_score))
#sorted(students, key=get_score)
 
# With lambda (clean and idiomatic)

print(sorted(students, key=lambda s: s["score"]))