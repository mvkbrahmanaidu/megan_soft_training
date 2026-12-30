# def make_numbers():

#     print("  [Step A] Function woke up! Preparing 1...")

#     yield 1
 
#     print("  [Step B] Function resumed! Preparing 2...")

#     yield 2
 
#     print("  [Step C] Function resumed! Preparing 3...")

#     yield 3
 
#     print("  [Step D] No more yields left!")
 
# # 1. Calling the function does NOT run a single line inside it!

# gen = make_numbers()

# print("Generator created:", gen)
 
# # 2. First next() -> runs until the FIRST yield, then FREEZES

# print("Got:", next(gen))
 
# # 3. Second next() -> wakes up AFTER yield 1, runs until yield 2, then FREEZES

# print("Got:", next(gen))
 
# # 4. Third next() -> wakes up AFTER yield 2, runs until yield 3, then FREEZES

# print("Got:", next(gen))


# def atm():
#     yield 500
#     yield 500
#     yield 200
# cash = atm()
# print(next(cash))
# print(next(cash))
# print(next(cash))

# def playlist():
#     yield "Song A"
#     yield "Song B"
#     yield "Song C"
# player = playlist()
# print(next(player))
# print(next(player))

# #student roll numbers
# def roll_numbers():
#     for number in range(1, 6):
#         yield number
# students = roll_numbers()
# for roll in students:
#     print(roll)

# # 5. Inventory Stock Monitoring
# products = [
#     {"name": "Laptop", "stock": 5},
#     {"name": "Mouse", "stock": 25},
#     {"name": "Keyboard", "stock": 8},
#     {"name": "Monitor", "stock": 15},
#     {"name": "USB Cable", "stock": 3}
# ]
# def low_stock_products(products):
#     for product in products:
#         if product["stock"] < 10:
#             yield product["name"]
# result = low_stock_products(products)
# for product in result:
#     print(product)

# #railway ticket one by one
# # def tickets():
# #     # for number in range(101, 104):
# #     #     yield number
# # gen = tickets()
# gen = (number for number in range(101, 104))
# print(next(gen))
# print(next(gen))
# print(next(gen))

#bonous 2k for employees
# def salaries():
#     employees = {
#         "Brahma": 30000,
#         "Ravi": 40000,
#         "Arjun": 50000
#     }
#     for name, salary in employees.items():
#         yield name, salary + 2000
# gen = salaries()
# print(next(gen))
# print(next(gen))
# print(next(gen))

books = (book for book in ["Python", "Java", "SQL"])
print(next(books))
print(next(books))
print(next(books))
# for book in books:
#     print(book)

