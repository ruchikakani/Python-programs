# Create a Class Programmer for storing information of few programmers working at Microsoft.

class Programmer:
    company = "Microsoft"

    def __init__(self, name, city, role, salary):
        self.name = name
        self.city = city
        self.role = role
        self.salary = salary

    def info(self):
        print(f"Name: {self.name}")
        print(f"City: {self.city}")
        print(f"Role: {self.role}")
        print(f"Salary: {self.salary}")
        
p1 = Programmer("Jiya", "Gandhinagar", "Intern", 50000)
p1.info()

print("")

p2 = Programmer("Richa", "Ahmedabad", "HR", 120000)
p2.info()



