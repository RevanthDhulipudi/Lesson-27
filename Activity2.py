class Person:
    def __init__(self,name,idnumber):
        self.name =  name
        self.idnumber = idnumber

    def display(self):
        print("The Name of the person is",self.name)
        print("The ID Number is",self.idnumber)

class Employee(Person):
    def __init__(self, name, idnumber,salary,post):
        self.salary = salary
        self.post = post
        Person.__init__(self,name,idnumber)
    
obj = Employee("Rahul",886012,200000,"Intern")
obj.display()
           