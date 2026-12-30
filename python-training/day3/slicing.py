print("--LIST--")   
# a = [10, 20, 30, 20, 40]
# # Slicing
# print(a[0])      
# print(a[-1])     
# print(a[1:4])   
# print(a[:3])     
# print(a[2:])     
# print(a[::2])    
# print(a[::-1])  

# # Operations

# a.append(50)     
# a.insert(1, 15)  
# a.extend([60, 70])
# a.remove(20)      
# print(a.pop())  
# print(a.pop(0))  
# a.sort()         
# a.reverse()      
# print(a.count(20))
# print(a.index(30))
# print(len(a))    
# print(30 in a)    
# a.clear()        

print("--TUPLE--")  

# b = (10, 20, 30, 20, 40)

# print(b[0])       
# print(b[1:4])     
# print(b[::-1])   

# print(b.count(20)) 
# print(b.index(30)) 
# print(len(b))
# print(30 in b)

# c = list(b)
# c.append(50)
# b = tuple(c)
# print(b)

print("--SET--")  


# s = {10, 20, 30, 20, 40}
# print(s)          

# # Slicing - DIRECT GA RADU
# # print(s[0]) -> ERROR, order ledu kabatti
# print(list(s)[0:2]) # list ga marchi slicing

# # Operations
# s.add(50)        
# s.update([60, 70])
# s.remove(10)      
# s.discard(100)   
# print(s.pop())   
# print(len(s))
# print(30 in s)


print("--DICTIONARY--")

d = {"name": "Brahma", "age": 23, "marks": 90}

# Slicing 

print(d["name"])              
print(d.get("age"))           
print(d.get("city", "no"))    
print(list(d.keys())[0:3])   
print(list(d.values())[0:3])
print(list(d.items())[0:3])

# Operations

d["city"] = "Hyderabad"  
d["age"] = 24           
d.update({"phone": 9999, "marks": 95}) 
print(d.pop("city"))     
print(d.keys())         
print(d.values())        
print(d.items())        
print("name" in d)      
print(len(d))



