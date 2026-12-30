nums = [1, 2, 3, 4, 5, 6]
evens_sq = [n * n for n in nums if n % 2 == 0]#[ WHAT_TO_KEEP   for ITEM in COLLECTION   if CONDITION ]

print(evens_sq) 

nums=[1,2,3,4,5,6,7,8,9,10 ]#want n*n for each n in nums
mylist=[]
for n in nums:
    mylist.append(n*n)
print(mylist)
mylist=[n*n for n in nums]
print(mylist)

nums=[1,2,3,4,5,6,7,8,9,10 ]
my_list=[]
for n in nums:
    if n%2==0:
        my_list.append(n)
print(my_list)
my_list=[n for n in nums if n%2==0]
print(my_list)

#want (letter, num) for each letter in "abc" and for each num in range(4)
nums=[1, 2, 3, 4, 5]
my_list=[]
for letter in "abc":
    for num in range(4):
     my_list.append((letter, num))
print(my_list)

my_list=[(letter,num) for letter in "abc" for num in range(4)]
print(my_list)

nums = [1, 2, 3, 4, 5, 6]
# --- Traditional Loop (4 lines) ---
evens_sq = []
for n in nums:
    if n % 2 == 0:
        evens_sq.append(n * n)
print(evens_sq)   


# --- List Comprehension (1 line) ---
evens_sq = [n * n for n in nums if n % 2 == 0]
print(evens_sq) 



nums = [1, 2, 3, 4, 5, 6]
# --- Dict Comprehension ---
square_map = {n: n * n for n in nums if n % 2 == 0}
print(square_map) # {2: 4, 4: 16, 6: 36}


square_map = {n: n * n for n in range(1, 7) if n % 2 == 0}
print(square_map)
# {2: 4, 4: 16, 6: 36}
square_map = {n: n * n for n in [1, 2, 3, 4, 5, 6] if n % 2 == 0}
print(square_map)

# --- Set Comprehension (auto-deduplicates!) ---
words = ["Python", "SQL", "python", "GenAI", "sql"]
unique_lower = {w.lower() for w in words}
print(unique_lower) # {'python', 'sql', 'genai'}

words = ["Python", "SQL", "python", "GenAI", "sql"]
unique = {w for w in words}
print(unique) 


matrix = [[1, 2, 3], [4, 5, 6]]
 
# flat = []
# for row in matrix:          # 1. Outer loop
#     for num in row:         # 2. Inner loop
#         flat.append(num)    # 3. Result
 
# print(flat)  # [1, 2, 3, 4, 5, 6]
flat=[num for row in matrix for num in row]
print(flat)






#Scenario: Stripping accidental whitespace and standardizing a list of customer phone numbers or names from a form submission.
raw_names = ["  mvk ", "Brahma", "  naidu  "]
clean_names = []
for name in raw_names:
    clean_names.append(name.strip().title())
print(clean_names)
#list comprehension
clean_names1 = [name.strip().title() for name in raw_names]
print(clean_names1)



#Scenario: Creating initials from a list of names.
names = ["Ravi", "Sita", "Arjun"]
initials = []
for name in names:
    initials.append(name[0])
print(initials)

#list comprehension
lst=[name[0] for name in names]
print(lst)

#Scenario: Filtering a list of daily temperatures to keep only the hot days (above 35°C)
temps=[30,38,32,41,29,36,48,50]
hotdays=[]
for t in temps:
    if t > 35:
        hotdays.append(t)
print(hotdays)

#list comprehension
temp1=[t for t in temps if t>35]
print(temp1)

#sorted
hot_days = sorted([t for t in temps if t > 35], reverse=False)
print(hot_days)






