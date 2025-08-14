class Employee:
  def __init__(self, name, id):
    self.name = name
    self.id = id

class Programmer(Employee):
  def __init__(self, name, id, lang):
    super().__init__( name, id)
    self.lang = lang

rohan = Employee("Rohan Das", "420")
harry = Programmer("Harry", "2345", "Python")
print(harry.name)
print(harry.id)
print(harry.lang)

class Parent:
    def __init__(self):
        self.parent_var = 10

    def parent_method(self):
        print("This is a method from the parent class")

class Child(Parent):
    def __init__(self):
        super().__init__()  # Calls the parent class constructor
        self.child_var = 20

    def child_method(self):
        super().parent_method()  # Calls the parent class method
        print("This is a method from the child class")

# Creating an instance of the Child class
child_instance = Child()

# Accessing parent class method and child class method
child_instance.child_method()

