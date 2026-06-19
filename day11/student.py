class student:
    def __init__(self,name,age):
       self.name = name
       self.age = age
    def display(self,name,age):
        print("Name",name)
        print("Age",age)
student1 = student("Alice",20)
print(student1)
student1.display("megha",20)