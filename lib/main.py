from student_data import students, student_courses
from data_processing import format_student_data, display_students
from filters import filter_students_by_major
from set_operations import unique_courses, unique_majors
from data_generator import student_generator

'''display all students'''
display_students(students)

'''display students by major'''
filtered_students = filter_students_by_major(students, "Computer Science")
display_students(filtered_students)

'''display unique majors'''
print("Unique Majors:")
for major in unique_majors(students):
    print(major)

'''display students by major using generator'''
print("Students in Computer Science:")
for student in student_generator(students, "Computer Science"):
    print(format_student_data(student))

'''display unique courses'''
print("Unique Courses:")
for course in unique_courses(student_courses):
    print(course)
