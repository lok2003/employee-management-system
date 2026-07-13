employees = {}

def add_employee(data):
    emp_id = int(input("Enter Employee ID: "))
    if emp_id in data:
        print("Employee Id is already exists.")
        return
    emp_name = input("Enter Employee Name: ")
    emp_dept = input("Enter Employee Department: ")
    emp_salary = int(input("ENter your Salary: "))
    data[emp_id] = {
        "name" : emp_name,
        "department": emp_dept,
        "salary": emp_salary
    }
    print("Employee Added Successfully.")

def display_employee(data):
    if not data:
        print("No employees Found.")
    else:
        for emp_id, details in data.items():
            print("-" * 30)
            print(f"ID         : {emp_id}")
            print(f"Name       : {details['name']}")
            print(f"Department : {details['department']} ")
            print(f"Salary     : {details['salary']}")
            print("-" * 30)

def search_employee(data):
    if not data:
        print("Employees Not Found.")
        return
    emp_id = int(input("Enter Employee ID: "))
    if emp_id not in data:
        print("Employee Not Found.")
    else:
        print("-" * 30)
        print(f"Employee ID     : {emp_id}")
        print(f"Employee Name   : {data[emp_id]['name']}")
        print(f"Employee Dept   : {data[emp_id]['department']} ")
        print(f"Employee Salary : {data[emp_id]['salary']}")
        print("-" * 30)

def update_employee(data):
    if not data:
        print("Employee Not Found")
        return
    emp_id = int(input("Enter Employee ID: "))
    if emp_id not in data:
        print("Employee Not Found.")
    else:
        new_name = input("Enter New Name: ")
        new_department = input("Enter New Department: ")
        new_salary = int(input("Enter New Salary: "))
        data[emp_id]["salary"] = new_salary
        data[emp_id]["name"] = new_name
        data[emp_id]["department"] = new_department
        print("-" * 30)
        print(f"Employee ID:  {emp_id}")
        print(f"Employee Name : {data[emp_id]['name']}")
        print(f"Employee Department : {data[emp_id]['department']}")
        print(f"Employee Salary : {data[emp_id]['salary']}")
        print("-" * 30)

def delete_employee(data):
    if not data:
        print("Employees Not Found")
        return
    emp_id = int(input("Enter Employee ID: "))
    if emp_id not in data:
        print("Employee Not Found.")
    else:
        del data[emp_id]
        print("-" * 30)
        print("Employee Deleted Successfully.")
        print("-" * 30)

def highest_salary(data):
    if not data:
        print("Employees Not Found.")
        return
    # high_salary = 0
    # high_id = None
    first_id = next(iter(data))
    high_salary = data[first_id]["salary"]
    high_id = first_id
    for emp_id, details in data.items():
        if details["salary"] > high_salary:
            high_salary = details["salary"]
            high_id = emp_id
    print("-" * 30)
    print("Highest Salary employee Details.")
    print(f"Employee ID     : {high_id}")
    print(f"EMployee Name   : {data[high_id]['name']}")
    print(f"Employee Dept   : {data[high_id]['department']}")
    print(f"Employee Salary : {data[high_id]['salary']} ")
    print("-" * 30)
def lowest_salary(data):
    if not data:
        print("Employees Not Found.")
        return
    emp_id = next(iter(data))
    low_salary = data[emp_id]["salary"]
    lowest = emp_id
    for emp_id, details in data.items():
        if details["salary"] < low_salary:
            low_salary = details["salary"]
            lowest = emp_id
    print("-" * 30)
    print("Lowest Salary")
    print(f"Employee ID   : {lowest}")
    print(f"Employee Name : {data[lowest]['name']}")
    print(f"Employee Dept : {data[lowest]['department']}")
    print(f"EMployee Salary: {data[lowest]['salary']}")
    print("-" * 30)

def average_salary(data):
    if not data:
        print("Employees Not Found.")
        return
    total = 0
    for details in data.values():
        total += details["salary"]
    average = total / len(data)
    print("-" * 30)
    print(f"Average Salary: {average:.2f}")
    print("-" * 30)

def department_count(data):
    if not data:
        print("Employees Not Found.")
        return
    count = {}
    for details in data.values():
        dept = details["department"]
        if dept in count:
            count[dept] += 1
        else:
            count[dept] = 1
    for dept, total in count.items():
        print("-" * 30)
        print(f"{dept}: {total}")
        print("-" * 30)

while True:
    print("1. Add Employee")
    print("2. Display Employee")
    print("3. Search Employee")
    print("4. Update Salary")
    print("5. Delete Employee")
    print("6. Highest Salary")
    print("7. Lowest Salary")
    print("8. Average Salary")
    print("9. Department Count")
    print("10. Exit")

    choice = int(input("Enter Your Choice: "))
    if choice == 1:
        add_employee(employees)
    elif choice == 2:
        display_employee(employees)
    elif choice == 3:
        search_employee(employees)
    elif choice == 4:
        update_employee(employees)
    elif choice == 5:
        delete_employee(employees)
    elif choice == 6:
        highest_salary(employees)
    elif choice == 7:
        lowest_salary(employees)
    elif choice == 8:
        average_salary(employees)
    elif choice == 9:
        department_count(employees)
    elif choice == 10:
        print("Thanks.")
        break
    else:
        print("Invalied Choice. Try Again")
