# This module contains operations related to sets.

''''''
def unique_majors(student_list):
    """
    Return a set of unique student majors using set comprehension.
    Extract the major field from each student record.
    """
    return {student[2] for student in student_list}

'''find all unique courses in the student list'''
def unique_courses(student_courses):
    """
    Return a set of unique courses across all students.
    """
    return {course for student_id, courses in student_courses.items() for course in courses}

def student_courses(student_list):
    """
    Return a dictionary mapping student IDs to their courses.
    The function should:
    - Loop through the student_list and extract the student ID and courses.
    - Return a dictionary where keys are student IDs and values are lists of courses.
    """
    return {student[0]: student[3] for student in student_list}
