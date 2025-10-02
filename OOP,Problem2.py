class StudentGradingSystem:
    def __init__(self):
        self.grades = []

    def add_grade(self, grade):
        if grade == -1:
            return False
        elif 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print(f"Invalid grade: {grade} (ignored)")
        return True

    def calculate_results(self):
        if not self.grades:
            return "No valid grades entered."

        avg = sum(self.grades) / len(self.grades)
        point_grade = round(((100 - avg) + 10) / 10, 2)

        if avg < 50:
            remarks = "Dropped"
        elif avg < 75:
            remarks = "Failed"
        elif 75 <= avg <= 79:
            remarks = "Passed – Satisfactory"
        elif 80 <= avg <= 84:
            remarks = "Passed – Good"
        elif 85 <= avg <= 89:
            remarks = "Passed – Average"
        elif 90 <= avg <= 99:
            remarks = "Passed – Very Good"
        elif avg == 100:
            remarks = "Passed – Excellent"
        else:
            remarks = "Invalid"

        return {
            "Grades": self.grades,
            "Average": round(avg, 2),
            "Point Grade": point_grade,
            "Remarks": remarks
        }


# Demo Run
if __name__ == "__main__":
    grading = StudentGradingSystem()

    while True:
        try:
            g = int(input("Enter grade (or -1 to finish): "))
            if not grading.add_grade(g):
                break
        except ValueError:
            print("Please enter a valid number.")

    results = grading.calculate_results()
    print("Results:", results)
