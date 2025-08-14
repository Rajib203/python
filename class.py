class Employee:
    company="Apple"
    def show(self):
        print(f"the name of employee is {self.name} and company is {self.company}")
        def changecompany(cls,newcompany):
            cls.company=newcompany

e1=Employee()
e1.name="rajib"
e1.show()
e1.changecompany("tesla")
e1.show()