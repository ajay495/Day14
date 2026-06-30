class Student:
    def get_details(self):
        self.name = input("Enter Student Name: ")
        self.roll_no = input("Enter Roll Number: ")
        self.course = input("Enter Course: ")
        self.semester = input("Enter Semester: ")

class College(Student):
    def get_college_details(self):
        self.college_name = input("Enter College Name: ")
    def display(self):
            print("Name      :", self.name)
            print("Roll No   :", self.roll_no)
            print("Course    :", self.course)
            print("Semester :", self.semester)
            print("College Name :", self.college_name)

S1 = College()

S1.get_details()

S1.get_college_details()

S1.display()