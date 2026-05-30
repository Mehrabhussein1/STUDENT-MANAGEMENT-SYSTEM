class Student:

    def __init__(self,name,bangla1,bangla2,english1,english2,highermath1,highermath2,physics1,physics2,chemistry1,chemistry2,biology1,biology2,ict):
        
        self.name = name
        self.bangla1 = bangla1
        self.bangla2 = bangla2
        self.english1 = english1
        self.english2 = english2
        self.highermath1 = highermath1
        self.highermath2 = highermath2
        self. physics1 = physics1
        self.physics2 = physics2
        self.chemistry1 = chemistry1
        self.chemistry2 = chemistry2
        self.biology1 = biology1
        self.biology2 = biology2
        self.ict = ict


        self.total_marks= self.calculate_total_marks()
        self.average= self.calculate_average()
        self.grade = self.calculate_grade()



    def calculate_total_marks(self):

        total_marks= (self.bangla1 + self.bangla2 + self.biology1 + self.biology2 + self.physics1 + self.physics2 + self.english1 + self.english2 + self.chemistry1 + self.chemistry2 + self.highermath1 + self.highermath2 + self.ict)
        return total_marks


    def calculate_average(self):
        average = (self.total_marks/13)
        return average

    def calculate_grade(self):
        if self.average >= 80:
            return "A+"
        elif self.average >= 70:
            return "A"
        elif self.average >= 60:
            return "B"
        elif self.average >= 50:
            return "C"
        elif self.average >= 40:
            return "D"
        elif self.average >= 33:
            return "E"
        elif self.average < 33:
            return "F"
        
    def display_info(self):
        print("--------------name---------------")
        print(f"Name: {self.name}")
        print("-------------marks----------------")
        print(f"Bangla 1: {self.bangla1}")
        print(f"Bangla 2: {self.bangla2}")
        print(f"English 1: {self.english1}")
        print(f"English 2: {self.english2}")
        print(f"Higher Math 1: {self.highermath1}")
        print(f"Higher Math 2: {self.highermath2}")
        print(f"Physics 1: {self.physics1}")
        print(f"Physics 2: {self.physics2}")
        print(f"Chemistry 1: {self.chemistry1}")
        print(f"Chemistry 2: {self.chemistry2}")
        print(f"Biology 1: {self.biology1}")
        print(f"Biology 2: {self.biology2}")
        print(f"ICT: {self.ict}")
        print("---------------RESULT---------------")
        print(f"Total Marks: {self.total_marks}")
        print(f"Average: {self.average}")
        print(f"Grade: {self.grade}")
       

class StudentManagementSystem:
    def __init__(self):

        self.students = []

    #Add student

    def add_student(self):
        name = input("Enter student name: ")
        bangla1 = int(input("Enter Bangla 1 marks: "))
        bangla2 = int(input("Enter Bangla 2 marks: "))
        english1 = int(input("Enter English 1 marks: "))
        english2 = int(input("Enter English 2 marks: "))
        highermath1 = int(input("Enter Higher Math 1 marks: "))
        highermath2 = int(input("Enter Higher Math 2 marks: "))
        physics1 = int(input("Enter Physics 1 marks: "))
        physics2 = int(input("Enter Physics 2 marks: "))
        chemistry1 = int(input("Enter Chemistry 1 marks: "))
        chemistry2 = int(input("Enter Chemistry 2 marks: "))
        biology1 = int(input("Enter Biology 1 marks: "))
        biology2 = int(input("Enter Biology 2 marks: "))
        ict = int(input("Enter ICT marks: "))

        student = Student(name,bangla1,bangla2,english1,english2,highermath1,highermath2,physics1,physics2,chemistry1,chemistry2,biology1,biology2,ict)
        
        self.students.append(student)
        print("Student added successfully!")

    #Display all students
    def show_students(self):

        if len(self.students)==0:
            print("NO STUDENTS FOUND!")
            return
        else:
            for index, student in enumerate(self.students, start=1):

                print(f"\n########## STUDENT {index} ##########")

                student.display_info()
            return
    

    def remove_student(self):
        if len(self.students) == 0:
            print("NO STUDENTS FOUND!")
            return
        else:
            found = False
            remove_name=input("Enter the name you want to remove: ")

            for student in self.students:
                if student.name.lower() == remove_name.lower():
                    self.students.remove(student)
                    found = True
                    print(f"Student {student.name} removed successfully!")
                    break
            if found == False:
                print("Student Not Found!")
            return
        
    def search_student(self):
        search_name = input("Enter name for search: ")
        found = False
        for student in self.students:
            if student.name.lower() == search_name.lower():
                found = True
                student.display_info()
                break
        if found == False:
            print("Name not found !")
            return
        
    
        
    def menu(self):
        while True:
            print("\n====================================")
            print(" STUDENT MANAGEMENT SYSTEM ")
            print("====================================")
            print("1. Add Student")
            print("2. Show All Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. Exit")
        
            choice = int(input("Enter your choice: "))
            if choice == 1:
                self.add_student()
            elif choice ==2:
                self.show_students()
            elif choice == 3:
                self.search_student()
            elif choice == 4:
                self.remove_student()
            elif choice == 5:
                print("Thanks for using the Student Management System. Goodbye!")
                break
            else:
                print("\nInvalid Choice, Try again !")


#main code 

system = StudentManagementSystem()
system.menu()