# This module initializes student records.

# Define a list of students stored as tuples (ID, Name, Major)
students = [
# Store student records using a list of tuples


    (101, "Alice Johnson", "Computer Science"),
    (102, "Bob Smith", "Mathematics"),
    (103, "Charlie Davis", "Physics"),
    (104, "David Wilson", "Computer Science"),
    (105, "Eve Lewis", "Mathematics"),

]

#student lookup

student_lookup = {
    student[0]: student for student in students}

'''store completed courses using sets'''
student_courses = {
    101: {"CS101", "CS102", "MATH101"},
    102: {"MATH101", "MATH102"},
    103: {"PHYS101", "PHYS102"},
    104: {"CS101", "CS103"},
    105: {"MATH101", "MATH103"},
}   