nums = ["rahul", "raju", "rajesh","rahul","brahma","raju"]
# my_set=set()
# for n in nums:
#     my_set.add(n)   
# print(my_set)

my_set={n for n in nums}
print(my_set)


words = ["a","a","b","c","b","d"]
# letters = set()
# for w in words:
#     letters.add(w[0])
letters={w[0] for w in words}
print(letters)  

# 1. IT Department: Find Unique Software Applications

software = ["Python", "Excel", "Teams", "Python", "Outlook", "Excel", "Teams"]
unique_software = {app for app in software}

print(sorted(unique_software))


# 2. Employee Database: Find Unique Departments

employees = [{"name": "Alice", "department": "IT"}, 
    {"name": "Bob", "department": "HR"}, 
    {"name": "Charlie", "department": "IT"}, 
    {"name": "David", "department": "Finance"}, 
    {"name": "Emma", "department": "HR"}
]

departments = {emp["department"] for emp in employees}

print(sorted(departments))


# 3. Website Application: Find Unique Visitors

visitors = [101, 102, 103, 101, 104, 102, 105]

unique_visitors = {
    user for user in visitors
}

print(sorted(unique_visitors))



# Scenario: You have a travel log with repeat trips, and you only want a list of unique cities you visited.
trips = ["Hyderabad", "Goa", "Hyderabad", "Pune", "Goa","vizag","vizag"]
unique_cities = set()
for city in trips:
    unique_cities.add(city)
print(unique_cities)

#comprehension
unique_cities = {city for city in trips}
print(unique_cities)


#Scenario: Finding which unique vowels appear in a word.
word = "Hey there how are you"
vowels = set()
for letter in word:
    if letter in "aeiou":
        vowels.add(letter)
print(vowels)

#comprehension
vol={letter for letter in vowels}
print(vol)
