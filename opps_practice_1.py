# Create a class which take the name of student with mark obtained of 3 subject and give the average of marks
class Student:
    def __init__(self,name, marks):
        self.name=name
        self.marks=marks
    def getAVG(self):
        sum=0
        for val in self.marks:
            sum+=val
        print(f"Hi {self.name},\nYur Average mark is: {sum/3}")


s1=Student("Mohamad Aslam",[98,96,97])
s1.getAVG()
