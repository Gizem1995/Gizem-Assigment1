class Student:
    best_subs = list()

    def __init__(self, name: str, student_id: int, courses_and_grades: dict):
        self.name = name
        self.student_id = student_id
        self.courses_and_grades = courses_and_grades

    def get_average_grade(self):
        #solution =  (self.courses_and_grades['Math']+self.courses_and_grades['History']+self.courses_and_grades['Sport'])/3 #statt grade= courses_and_grades
        print("Ergebnis", sum(self.courses_and_grades) / len(self.courses_and_grades) )

    def add_course_and_grade(self,course_name, grade):
        self.courses_and_grades[course_name] = grade #statt grade = courses_and_grades
    
    def get_honors_courses(self,threshold=90):
        for sub, var in self.courses_and_grades.items():
            if threshold <= var:
                print('Fach', sub, 'Note', var, 'ist höher als 90')
                self.best_subs.append(sub)

def add_course_and_grade(self):
        for sub, var in self.grades.items():
                print('Fach', sub, 'Note', var, 'ist höher als 90')

     

print('test')

all_student = list()
s1 = Student("Anna", 20, {"Math": 88, "History": 92, "Sport": 100})

s2 = Student("Ben", 22, {"Math": 70, "History": 60, "Sport": 95})

s3 = Student("Clara", 19, {"Math": 95, "History": 100, "Sport": 50})

# In die Liste einfügen
all_student.extend([s1, s2, s3])

print(type({"Math": 95, "History": 100, "Sport": 50}))

for child in all_student:
    if 80 > child.get_average_grade():
        print('nice')
   