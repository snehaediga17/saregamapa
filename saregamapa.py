# bad_code.py

class Student:  # God Class (too many responsibilities)
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def calculate_average(self):  # Long Method with duplication
        total = 0
        for m in self.marks:
            total += m
        avg = total / len(self.marks)

        # duplicated logic
        total2 = 0
        for m in self.marks:
            total2 += m
        avg2 = total2 / len(self.marks)

        return (avg + avg2) / 2  # unnecessary duplication

    def print_details(self):  # Uses magic numbers
        print("Name:", self.name)
        print("Age:", self.age)
        if self.age > 18:  # Magic number
            print("Adult")
        else:
            print("Minor")
