# 1. Employee Management: Calculate Salary Increments
employees = {"Sai": 43000, "Mahesh": 60000, "Surya": 50000}
updated_salaries = {name: salary * 1.10 for name, salary in employees.items()}
print(updated_salaries)

# 2. Training Management: Assign Grades to Students

students = {"brahma": 92,"Madhav": 74,"Sudhir": 58,"Srinivas": 35}
grades = {name : ( "A" if marks >= 90 else "B" if marks >= 70 else "C" if marks >= 50 else "Fail")for name, marks in students.items()}
print(grades)


# 3. Banking: Identify High Balance Accounts

accounts = {"rahul": 50000,"raju": 150000,"aravind": 75000,"Srinivas": 200000}
high_balance_accounts = {name: balance for name, balance in accounts.items() if balance > 100000}
print(high_balance_accounts)

#Scenario: Making a quick lookup dictionary showing how many letters are in each word.
words = ["apple", "kiwi", "mango"]
word_lengths = {}
for w in words:
    word_lengths[w] = len(w)
print(word_lengths)

#comprehension
word_lengths = {w: len(w) for w in words}
print(word_lengths)


#Scenario: Cutting all item prices in half for a clearance sale.
prices = {"Milk": 60, "Bread": 40, "Eggs": 120}
sale_prices = {}
for item, price in prices.items():
    sale_prices[item] = price / 2
print(sale_prices)

#comprehension
sale_prices = {item: price / 2 for item, price in prices.items()}
print(sale_prices)
