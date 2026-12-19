class Student:

    def __init__(self, name):
        self.name = name
        self.grades = {}

    def add_grade(self, subject, grade):
        if subject in self.grades:
            self.grades[subject].append(grade)
        else:
            self.grades[subject] = [grade]

    def get_average_grade(self, subject):
        if subject in self.grades:
            grades_list = self.grades[subject]
            return sum(grades_list) / len(grades_list)
        else:
            return 0

    def get_overall_average_grade(self):
        grades = []
        for subject, grade_list in self.grades.items():
            grades.extend(grade_list)
        if grades:
            return sum(grades) / len(grades)
        else:
            return 0

student1 = Student("Олександр")
student1.add_grade("Математика", 10)
student1.add_grade("Математика", 9)
student1.add_grade("Математика", 11)
student1.add_grade("Історія", 8)
student1.add_grade("Історія", 10)
student1.add_grade("Фізика", 9)
student1.add_grade("Фізика", 9)
student1.add_grade("Фізика", 10)

avg_math = student1.get_average_grade("Математика")
print(f"Середня оцінка з математики: {avg_math:.2f}")

overall_avg = student1.get_overall_average_grade()
print(f"Загальна середня оцінка: {overall_avg:.2f}")
