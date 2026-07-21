try:
    grade_of_the_student = int(input("Enter the grade of the student: "))

    if grade_of_the_student >= 90 and grade_of_the_student <= 100:
        print("A")
    elif grade_of_the_student >= 80 and grade_of_the_student < 90:
        print("B")
    elif grade_of_the_student >= 70 and grade_of_the_student < 80:
        print("C")
    elif grade_of_the_student >= 60 and grade_of_the_student < 70:
        print("D")
    elif grade_of_the_student > 100 or grade_of_the_student < 0:
        print("Invalid grade. Please enter a grade between 0 and 100.")
    else:
        print("E")

except ValueError:
    print("Invalid character. Please enter a number.")