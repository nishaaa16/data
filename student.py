class Student:
    def __init__(self, name, marks):
        self.name = name
        if marks < 0 or marks > 100:
            raise ValueError("Marks 0 to 100 kulla dhan irukanum!")
        self.marks = marks

    def calculate_grade(self):
        if 90 <= self.marks <= 100:
            return "A"
        elif 75 <= self.marks <= 89:
            return "B"
        elif 50 <= self.marks <= 74:
            return "C"
        else:
            return "Needs improvement"

    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}, Grade: {self.calculate_grade()}")

students = []

try:
    students.append(Student("Priya", 92))
    students.append(Student("Rahul", 81))
    students.append(Student("Anitha", 65))
    students.append(Student("Kumar", 40))
    students.append(Student("Divya", 105))

except ValueError as e:
    print(f"Error: {e}")

print("\n--- Student Results ---")
for s in students:
    s.display()
    