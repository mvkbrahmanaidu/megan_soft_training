def register_skill(skill, user_skills=[]):
    user_skills.append(skill)
    return user_skills

# User 1 logs in
print("Alice:", register_skill("Python"))
# User 2 logs in (new user, no skills passed)
print("Bob:", register_skill("GenAI"))



def register_skill(skill, user_skills=[]):
    user_skills.append(skill)
    return user_skills
register_skill("Python")
register_skill("SQL")
print(register_skill("GenAI")) 


def register_skill(skill, user_skills=None):
    if user_skills is None:
        user_skills = []
    user_skills.append(skill)
    return user_skills
alice = register_skill("Python")
bob = register_skill("GenAI")   
print("Alice:", alice)  
print("Bob:", bob) 


def register_skills(skill, user_skills = []):
    if user_skills is not None:
        courses = []
        courses.append(skill)      # Both Alice and Bob end up with empty lists [] 
    return user_skills

print("Alice: ", register_skills("Python"))

print("Bob: ", register_skills("GenAI"))   




# 1. LIST
def register_list(skill, user_skills=None):
    if user_skills is None:
        user_skills = []  # Prathi sari kottha list
    user_skills.append(skill)
    return user_skills

print("List - Alice:", register_list("Python"))
print("List - Bob:", register_list("GenAI"))

# 2. TUPLE 
def register_tuple(skill, user_skills=None):
    if user_skills is None:
        user_skills = ()  # Prathi sari kottha tuple
    user_skills = user_skills + (skill,)
    return user_skills

print("Tuple - Alice:", register_tuple("Python"))
print("Tuple - Bob:", register_tuple("GenAI"))

# 3. DICT 
def register_dict(skill, level, user_skills=None):
    if user_skills is None:
        user_skills = {}  # Prathi sari kottha dict
    user_skills[skill] = level
    return user_skills

print("Dict - Alice:", register_dict("Python", "Beginner"))
print("Dict - Bob:", register_dict("GenAI", "Expert"))

# 4. SET 
def register_set(skill, user_skills=None):
    if user_skills is None:
        user_skills = set()  # Prathi sari kottha set
    user_skills.add(skill)
    return user_skills

print("Set - Alice:", register_set("Python"))
print("Set - Bob:", register_set("GenAI"))

