# This module contains functions to process student data.

def format_student_data(student):
    """
    Format student data for display.
    The function should return a formatted string containing:
    - Student ID
    - Student Name
    - Major
    such as: "ID: 10 | Name: Louis Medina | Major: Computer Science"
    """
    return f"ID: {student[0]} | Name: {student[1]} | Major: {student[2]}"

    

def display_students(student_list):
    """
    Display all student records.
    Loop through the student_list and print each student using format_student_data().
    """
    for student in student_list:
        print(format_student_data(student))

def find_student(student_lookup, student_id):
    """
    Find a student by ID using the student_lookup dictionary.
    The function should:
    - Check if the student_id exists in the student_lookup.
    - Return the student record if found, otherwise return None.
    """
    return student_lookup.get(student_id, None)

'''
    dictionary for students ina specific major
'''

def students_by_major(student_list, major):
    """
    Return a list of students filtered by major.
    The function should:
    - Use a list comprehension to filter students by the given major (case insensitive).
    - Return a new list containing only students that match the major.
    """
    return [student for student in student_list if student[2].lower() == major.lower()]