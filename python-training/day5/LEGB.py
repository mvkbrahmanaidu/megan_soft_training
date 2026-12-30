
#LEGB
#LOCAL ENCLOSING GLOBAL BUILT-IN

x='global x'
def test():
    #y='local y'
    x='local x'
    print(x)
    # print(y)
test()
print(x)


hospital_name = "Star hospital"
def patient_details():
    patient_name = "Krishna"
    print("Hospital: ", hospital_name)
    print("Patient: ", patient_name)
patient_details()

def employee_department():
    department = "IT"
    def employee_details():
        print("Department: ", department)
    employee_details()
employee_department()

balance = 5000
def deposit():
    global balance 
    balance += 2000
    print(balance)
deposit()
print(balance)

store_name = "ratnadeep"
def shopping_cart():
    discount = 10
    def bill():
        total_amount = 1000
        print("Store Name: ", store_name)
        print("Discount: ", discount)
        print("Total Amount: ", total_amount)
    bill()
shopping_cart()