'''Object-Oriented Programming (OOP) in Python is a coding 
style that organizes software design 
around data, or objects, rather than just functions and logic.'''

# class is a blue print of form of object
# creating a class
class Student:
    college_name="Nepal Mega college"
    # creating a constructer
    def __init__(self,name,age,address,course):
        self.name=name
        self.age=age
        self.address=address
        self.course=course
    
    def display_info(self):
        print(
            f"Name: {self.name}\n"
            f"Age: {self.age}\n"
            f"Address: {self.address}\n"
            f"Course: {self.course}"
        )
# Creating an object
student1=Student("Mohamad Aslam",20,"Chandrapur","BSC CSIT")
student2=Student("Mobisha Pokhrel",20,"Kathmandu","BSC CSIT")
student1.display_info()
student2.display_info()

