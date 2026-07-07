cloud-comp-collab-exercise# main.py
# This line connects Partner X's file directly to Sriram's functions
from analyzer import calculate_average, get_status

def generate_report():
    # Sample dataset of students and their marks
    student_data = {
        "Sriram": 85,
        "Partner X": 92,
        "Rahul": 45,
        "Ananya": 78
    }

    print("=== CLASS GRADE REPORT ===")
    
    # 1. Extract just the scores to send to Sriram's average calculator
    scores = list(student_data.values())
    class_average = calculate_average(scores)

    # 2. Loop through the data and use Sriram's status function for each student
    for student, score in student_data.items():
        status = get_status(score)
        print(f"{student}: {score} ({status})")

    # 3. Print the final summary
    print("-" * 26)
    print(f"Class Average: {class_average:.2f}")

if _name_ == "_main_":
    generate_report()