books = ["Page 1", "Page 2", "Page 3"]   # Iterable (the book)
 
bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)
 
print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)

print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)

print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)

print(next(bookmark))   # Nothing left! Raises StopIteration

#LIST ITERATOR
items = ["Milk", "Bread", "Rice", "Sugar"]

iterator = iter(items)

print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
# for item in iterator:
#     print("Items:",item)

orders = ["Pizza", "Burger", "Biryani", "Dosa"]
itr = iter(orders)
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))

# for order in itr:
#     print(order)
songs = ["Bones", "Believer", "Thunder", ["Demons", "Radioactive"]]

itr = iter(songs)

print(next(itr))
print(next(itr))
print(next(itr))

nested_songs = next(itr)

print(nested_songs[0])
print(nested_songs[1])

# 5. ATM  Cash
notes = [500, 500, 500, 500, 500]
note_iter = iter(notes)
amount = 0
while amount < 1500:
    try:
        note = next(note_iter)
        amount += note 
        print("Dispensed: ", note)
    except StopIteration:
        print("No more notes available")
        break 
print("Total Amount: ", amount)

#TUPLE ITERATOR

fruits=("apple","banana","cherry","dragon fruit")
iter=iter(fruits)
print(next(iter))
print(next(iter))
print(next(iter))
print(next(iter))

# for x in fruits:
#     print(x)

#STRing ITERATOR
mystr = "banana"
myit = iter(mystr)

print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))

# for x in mystr:
#   print(x)


#DICT
employee = {"name": "Brahma","age": 23,"department": "Ds"}
iterator = iter(employee.items())
print(next(iterator))
print(next(iterator))
print(next(iterator))
# for key, value in employee.items():
#     print(key, ":", value)


#enumerate (prints index)
students = ["Brahma", "Ravi", "Arjun"]
iterator = enumerate(students)
print(next(iterator))
print(next(iterator))
print(next(iterator))
# for name in enumerate(students):
#     print(name)

#zip (merges 2 lists )
students = ["Brahma", "Ravi", "Arjun"]
marks = [90, 85, 95]
iterator = zip(students, marks)
print(next(iterator))
print(next(iterator))
print(next(iterator))
# for name, mark in zip(students, marks):
#     print(name, mark)

#reversed() (used to reverse some data )
transactions = [100, 200, 300]
result = reversed(transactions)
print(list(result))

#sorted() (used to sort th data)
prices = [500, 100, 300, 200]
result = sorted(prices)
print(result)

#any() (returns True if at least ONE element is True)
marks = [20, 30, 45, 25]
result = any(mark >= 40 for mark in marks)
print(result)
# gen = (mark >= 30 for mark in marks)
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))

#all() returns True only if EVERY element is True.
marks = [60, 70, 80, 90]
result = all(mark >= 40 for mark in marks)
print(result)

# gen = (mark >= 40 for mark in marks)
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))