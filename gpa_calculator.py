"""GPA Calculator - calculate semester GPA from courses, credits and grades.
Usage: python3 gpa_calculator.py demo
       python3 gpa_calculator.py
"""
import sys

GRADE_POINTS = {"A+": 10, "A": 9, "B+": 8, "B": 7, "C+": 6, "C": 5, "D": 4, "F": 0}

def gpa(courses):
    """courses: list of (name, credits, grade). Returns (gpa, total_credits)."""
    points = sum(GRADE_POINTS[g] * c for _, c, g in courses)
    credits = sum(c for _, c, _ in courses)
    return (round(points / credits, 2) if credits else 0.0, credits)

def classification(value):
    if value >= 9: return "Outstanding"
    if value >= 8: return "Excellent"
    if value >= 7: return "Very Good"
    if value >= 6: return "Good"
    if value >= 5: return "Average"
    return "Needs Improvement"

def demo():
    courses = [("Maths", 4, "A+"), ("Physics", 4, "A"), ("Programming", 3, "B+"),
               ("English", 2, "A"), ("Electronics Lab", 2, "B")]
    value, credits = gpa(courses)
    print("=== GPA Calculation (Demo) ===")
    for name, cr, gr in courses:
        print(f"{name:<18} Credits {cr}  Grade {gr}  Points {GRADE_POINTS[gr]}")
    print(f"\nTotal credits: {credits}")
    print(f"GPA: {value} / 10  ({classification(value)})")
    print(f"Percentage equivalent: {round(value * 9.5, 1)}%")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo(); return
    courses = []
    try:
        n = int(input("How many courses? "))
        for i in range(n):
            name = input(f"Course {i+1} name: ").strip()
            cr = int(input("Credits: "))
            gr = input("Grade (A+, A, B+, B, C+, C, D, F): ").strip().upper()
            if gr not in GRADE_POINTS:
                print("Invalid grade, skipped."); continue
            courses.append((name, cr, gr))
    except ValueError:
        print("Please enter numbers for credits."); return
    value, credits = gpa(courses)
    print(f"\nGPA: {value} / 10 over {credits} credits ({classification(value)})")

if __name__ == "__main__":
    main()
