from StudentClass import Student
import csv
def add_student(all_students, first_name, last_name, kc=False, math=False, reading=False):
    # when using a dictionary to store students 
    key = (first_name, last_name)
    
    # check if student already exists 
    if key in all_students:
        student = all_students[key] 
        
        student.kc = student.kc or kc 
        student.math = student.math or math 
        student.reading = student.reading or reading 
        print(f"Existing student. Updated: {first_name} {last_name}")
        
    else: 
        print(f"Adding new student: {first_name} {last_name} ")
        all_students[key] = Student(first_name, last_name, kc, math, reading)
        
def add_studentSet(all_students, first_name, last_name, kc=False, math=False, reading=False):
    # when using a set to store Students 
    # check if student already exists 
    search_student = Student.search_key(first_name, last_name)
    for student in all_students:
        if student == search_student:
            student.kc = student.kc or kc 
            student.math = student.math or math 
            student.reading = student.reading or reading 
            print(f"Existing student. Updated: {first_name} {last_name}")
            break
                
    else: 
        print(f"Adding new student: {first_name} {last_name} ")
        all_students.add(Student(first_name, last_name, kc, math, reading))

def read_students(all_students, filepath, studentType):
    
    try:
        # Read student names from file 
        with open(filepath, "r") as file: 
            read_students = file.readlines()
            
            for student_name in read_students: 
                try: 
                    first_name = student_name.split(" ")[0]
                    last_name = " ".join(student_name.split(" ")[1:])
                    
                    flag_kwargs = {"kc": False, "math": False, "reading": False}
                    flag_kwargs[studentType.lower()] = True
                    add_student(all_students, first_name, last_name.strip(), **flag_kwargs)
                except Exception as e: 
                    print(f"Error adding {studentType} student from line '{student_name.strip()}': {e}")
    except FileNotFoundError:
        print(f"Error: {studentType} student file could not be found at {filepath}")
        
def create_csv(all_students, filepath): 
    with open(filepath, mode="w", newline="") as csvfile:
        fieldnames = ["First Name", "Last Name", "KC", "Math", "Reading"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames) 
        
        writer.writeheader() 
        for student in all_students.values(): 
            writer.writerow(student.to_dict()) # convert all Student objects to dictionaries 
        
    print(f"CSV file created to {filepath}")