# python project
# 1. Student Identity (tuplea and dictionaries)

student_registry = {
    1001: ("", "Computer Science", 2027),
    1002: ("Ananya Rao", "Mechanical Engineering", 2026)
}
print("===== STUDENT REGISTRY =====")

for sid, details in student_registry.items():
    print("Student ID:", sid)
    print("Name:", details[0])
    print("Major:", details[1])
    print("Graduation Year:", details[2])
    print()

    
    
# 2. Course Enrollment (Sets)

course_enrollments = {
    1001: {"CS101", "MATH202"},
    1002: {"ME201", "PHY101"}
}

def enroll_student(sid, course_code):

    if sid in course_enrollments:

        before = len(course_enrollments[sid])

        course_enrollments[sid].add(course_code)

        after = len(course_enrollments[sid])

        if before == after:
            print(f"Student {sid} is already enrolled in {course_code}")

        else:
            print(f"Course {course_code} added for Student {sid}")

    else:
        course_enrollments[sid] = {course_code}
        print(f"Student {sid} enrolled in {course_code}")

print("===== COURSE ENROLLMENT =====")

enroll_student(1001, "CS102")
enroll_student(1001, "CS101")

print()



# 3. Grade Tracking (Lists of Tuples)

grade_books = {
    1001: [("CS101", 85), ("MATH202", 90), ("CS102", 88)],
    1002: [("ME201", 78), ("PHY101", 82)]
}

def common_courses(student1, student2):

    if student1 in course_enrollments and student2 in course_enrollments:

        common = course_enrollments[student1].intersection(
            course_enrollments[student2]
        )

        return common

    else:
        return set()


print("===== COMMON COURSES =====")

common = common_courses(1001, 1003)

print("Common Courses:", common)

print()

def calculate_average(student_id):

    if student_id in grade_books:

        grades = grade_books[student_id]

        total = 0

        for course, grade in grades:
            total += grade

        average = total / len(grades)

        return average

    else:
        return 0


print("===== GPA CALCULATOR =====")

avg = calculate_average(1001)

print("Average Score of Student 1001 =", avg)

print()


def registry_auditor():

    print("===== REGISTRY AUDIT REPORT =====")

    for sid in student_registry:

        name = student_registry[sid][0]

        courses = course_enrollments.get(sid, set())

        print("Student ID :", sid)
        print("Student Name :", name)
        print("Courses :", courses)
        print()


# Calling auditor function
registry_auditor()
