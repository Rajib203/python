class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
e1=Employee("harry",12000)
print(e1.salary)
print(e1.name)
string="harry-12000"
e2=Employee(string.split("-")[0],string.split("-")[1])
print(e2.name)
print(e2.salary)

