# =================================================================
# Assignment Title: Student Result Management Terminal System (SRMTS)
# Student Name: [Your Name]
# Student ID: [Your ID]
# Course: Principles of Structured Programming (PROG103)
# Goal: SDG 4 - Quality Education
# =================================================================

def calculate_grade(score):
    """
    [span_2](start_span)Function 1: Applies logic to determine the grade based on score[span_2](end_span).
    [span_3](start_span)Demonstrates: Decision Structures (if, elif, else)[span_3](end_span).
    """
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "F"

def display_header():
    """
    [span_4](start_span)Function 2: Displays a clean terminal-based interface[span_4](end_span).
    [span_5](start_span)[span_6](start_span)Demonstrates: Modularity[span_5](end_span)[span_6](end_span).
    """
    print("\n" + "="*50)
    print("      LIMKOKWING UNIVERSITY - SRMTS v1.0")
    print("         Goal: Quality Education (SDG 4)")
    print("="*50)

def main():
    # [span_7](start_span)[span_8](start_span)Variables and Data Types[span_7](end_span)[span_8](end_span)
    # [span_9](start_span)student_list uses a List data type to store multiple records[span_9](end_span)
    student_list = []
    
    while True:
        display_header()
        print("1. Register New Student & Grade")
        print("2. View All Student Records")
        print("3. View System Summary")
        print("4. Exit System")
        print("-" * 50)
        
        choice = input("Select an option (1-4): ")

        if choice == '1':
            # [span_10](start_span)Input: Accepts user data relevant to the system[span_10](end_span)
            name = input("\nEnter Student Full Name: ").strip()
            student_id = input("Enter Student ID: ").strip()
            
            try:
                # [span_11](start_span)Data Type: Float for numeric scores[span_11](end_span)
                score = float(input(f"Enter assessment score for {name} (0-100): "))
                
                if 0 <= score <= 100:
                    # [span_12](start_span)[span_13](start_span)Processing: Logical program design[span_12](end_span)[span_13](end_span)
                    grade = calculate_grade(score)
                    
                    # Storing record in a dictionary
                    record = {
                        "id": student_id,
                        "name": name,
                        "score": score,
                        "grade": grade
                    }
                    student_list.append(record)
                    print(f"\n[SUCCESS] Record for {name} has been saved.")
                else:
                    print("\n[ERROR] Invalid score! Must be between 0 and 100.")
            except ValueError:
                print("\n[ERROR] Invalid input! Please enter a numerical value for the score.")

        elif choice == '2':
            # [span_14](start_span)Output: Clear and formatted output[span_14](end_span)
            if not student_list:
                print("\n[INFO] No records found in the system.")
            else:
                print("\n" + "-"*60)
                print(f"{'ID':<10} {'Name':<25} {'Score':<10} {'Grade':<5}")
                print("-" * 60)
                # [span_15](start_span)Iteration: Loop to process multiple records[span_15](end_span)
                for student in student_list:
                    print(f"{student['id']:<10} {student['name']:<25} {student['score']:<10.2f} {student['grade']:<5}")
                print("-" * 60)

        elif choice == '3':
            # Logic: Summary processing
            if not student_list:
                print("\n[INFO] No data available for summary.")
            else:
                total_students = len(student_list)
                total_score = sum(s['score'] for s in student_list)
                average = total_score / total_students
                print(f"\n--- SYSTEM SUMMARY ---")
                print(f"Total Records: {total_students}")
                print(f"Average Class Score: {average:.2f}")

        elif choice == '4':
            print("\nShutting down Student Result Management Terminal System... Goodbye!")
            [span_16](start_span)break # Exit the loop[span_16](end_span)
        
        else:
            print("\n[INVALID] Please choose a valid option (1-4).")

if __name__ == "__main__":
    main()