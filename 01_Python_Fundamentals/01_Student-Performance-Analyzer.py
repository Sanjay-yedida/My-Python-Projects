Name = input("Enter your name: ")
Roll_Number = input("Enter your roll number: ")
Student_Category = input("Enter your student category (e.g., Engineering, Science, Medical, Commerce): ")
Math_Marks = input("Enter your marks in Mathematics: ")
Physics_Marks = input("Enter your marks in Physics: ")
Programming_Marks = input("Enter your marks in Programming: ")
DataScience_Marks = input("Enter your marks in Data Science: ")

try:
    Math_Marks = int(Math_Marks)
    Physics_Marks = int(Physics_Marks)
    Programming_Marks = int(Programming_Marks)
    DataScience_Marks = int(DataScience_Marks)
except ValueError:
        print("Invalid input for marks. Please enter numeric values between 0 and 100.")

else:
    if Student_Category.lower() in ["engineering", "science", "medical", "commerce"] and 0 <= Math_Marks <= 100 and 0 <= Physics_Marks <= 100 and 0 <= Programming_Marks <= 100 and 0 <= DataScience_Marks <= 100:
        Total_Marks = Math_Marks + Physics_Marks + Programming_Marks + DataScience_Marks
        Average_Marks = Total_Marks / 4
        Percentage = (Total_Marks / 400) * 100
        Marks_List = [Math_Marks, Physics_Marks, Programming_Marks, DataScience_Marks]
        subjects = ["Mathematics", "Physics", "Programming", "Data Science"]

        Highest_Subject_Marks = max(Marks_List)
        Lowest_Subject_Marks = min(Marks_List)

        Highest_Subject_Name = [subjects[i] for i in range(len(Marks_List)) if Marks_List[i] == Highest_Subject_Marks]
        Lowest_Subject_Name = [subjects[i] for i in range(len(Marks_List)) if Marks_List[i] == Lowest_Subject_Marks]

        if Average_Marks >= 90:
            Grade = "Excellent"
        elif Average_Marks >= 80:
            Grade = "Very Good"
        elif Average_Marks >= 70:
            Grade = "Good"
        elif Average_Marks >= 60:
            Grade = "Average"
        elif Average_Marks >= 40:
            Grade = "Below Average"    
        else:
            Grade = "Poor"
        distinction = Average_Marks >=85 and Math_Marks >=75 and Physics_Marks >= 75 and Programming_Marks >= 75 and DataScience_Marks >= 75

        print("\n======== STUDENT PERFORMANCE REPORT ========\n")
        print(f"Student Name: {Name}")
        print(f"Roll Number: {Roll_Number}")
        print(f"Category: {Student_Category}")

        print("\n----------- SUBJECT DETAILS ----------\n")
        print(f"Mathematics: {Math_Marks}")
        print(f"Physics: {Physics_Marks}")
        print(f"Programming: {Programming_Marks}")
        print(f"Data Science: {DataScience_Marks}")

        print("\n----------- PERFORMANCE ----------\n")
        print(f"Total Marks: {Total_Marks}")
        print(f"Average Marks: {Average_Marks:.2f}")
        print(f"Percentage: {Percentage:.2f}%")
        print()
        print(f"Highest Marks: {Highest_Subject_Marks}({",".join(Highest_Subject_Name)})")
        print(f"Lowest Marks: {Lowest_Subject_Marks}({",".join(Lowest_Subject_Name)})")
        passed_subjects = 0
        failed_subjects = 0
        if Math_Marks > 40:
            passed_subjects += 1
        else:
            failed_subjects += 1    
        if Physics_Marks > 40:
            passed_subjects += 1
        else:
            failed_subjects += 1    
        if Programming_Marks > 40:
            passed_subjects += 1
        else:
            failed_subjects += 1
        if DataScience_Marks > 40:
            passed_subjects += 1
        else:
            failed_subjects += 1

        print("Subjects Passed: ", passed_subjects)
        print("Subjects Failed: ", failed_subjects)
        print()

        if passed_subjects == 4:
            print("Final Result: Pass")
        else:
            print("Final Result: Fail")

        print(f"Performance: {Grade}")
        if distinction:
            print("Academic Distinction: Yes")
        else:
            print("Academic Distinction: No")    

        print("\n===========================================\n")  

    elif Student_Category.lower() not in ["engineering", "science", "medical", "commerce"]:
            print("Invalid student category. Please enter a valid category (Engineering, Science, Medical, Commerce) ")        
    else:
        print("Invalid marks entered. Please ensure all marks are between 0 and 100.")        

