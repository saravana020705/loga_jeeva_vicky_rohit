print("=== MERGED VERSION - BOTH DEVELOPERS ===")
print("=== AGILE DA PROJECT - DEVELOPER 1 VERSION ===")

print("=== DEVELOPER 2'S VERSION OF AGILE PROJECT ===")

class Student:
    def __init__(self, name, id, course):
        self.name = name
        self.id = id
        self.course = course
    
    def display(self):
        return f"Student: {self.name}, ID: {self.id}, Course: {self.course}"

# Daily update - added student class
student1 = Student("John", 101, "Computer Science")
print("Student module initialized")
# TEAMMATE UPDATE: Added collaboration module on GitHub
