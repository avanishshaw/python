class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)   
        self.bonus = bonus

    def display(self):
        super().display()
        print(f"Bonus: {self.bonus}")


m1 = Manager("Aman", 50000, 10000)
m1.display()