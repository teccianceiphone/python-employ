import json
import os

class Employee:
    def __init__(self, emp_id, name, role, salary):
        self.emp_id = emp_id
        self.name = name
        self.role = role
        self.salary = salary

    def to_dict(self):
        return self.__dict__


class EmployeeManagementSystem:
    FILE = "employees.json"

    def __init__(self):
        self.employees = self.load_data()

    def load_data(self):
        if os.path.exists(self.FILE):
            with open(self.FILE, "r") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(self.FILE, "w") as f:
            json.dump(self.employees, f, indent=4)

    def add_employee(self):
        emp = Employee(
            input("ID: "),
            input("Name: "),
            input("Role: "),
            float(input("Salary: "))
        )
        self.employees.append(emp.to_dict())
        self.save_data()
        print("✅ Employee Added")

    def view_employees(self):
        if not self.employees:
            print("No records found.")
            return
        for e in self.employees:
            print(f"{e['emp_id']} | {e['name']} | {e['role']} | ₹{e['salary']}")

    def search_employee(self):
        emp_id = input("Enter Employee ID: ")
        for e in self.employees:
            if e["emp_id"] == emp_id:
                print(e)
                return
        print("❌ Employee Not Found")

    def update_employee(self):
        emp_id = input("Enter ID to Update: ")
        for e in self.employees:
            if e["emp_id"] == emp_id:
                e["name"] = input("New Name: ")
                e["role"] = input("New Role: ")
                e["salary"] = float(input("New Salary: "))
                self.save_data()
                print("🔁 Employee Updated")
                return
        print("❌ Employee Not Found")

    def delete_employee(self):
        emp_id = input("Enter ID to Delete: ")
        self.employees = [e for e in self.employees if e["emp_id"] != emp_id]
        self.save_data()
        print("🗑️ Employee Deleted")

    def menu(self):
        while True:
            print("\n--- Employee Management System ---")
            print("1. Add Employee")
            print("2. View Employees")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Exit")

            choice = input("Choose: ")

            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.view_employees()
            elif choice == "3":
                self.search_employee()
            elif choice == "4":
                self.update_employee()
            elif choice == "5":
                self.delete_employee()
            elif choice == "6":
                print("👋 Exiting...")
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    EmployeeManagementSystem().menu()
