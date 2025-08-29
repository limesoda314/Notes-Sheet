from StudentClass import Student  
from studentFunctions import read_students, create_csv
from createExcelSheets import generateSheets, sortSheets, add_names_to_main_sheet, add_hyper_links_to_main_sheet
import pandas as pd 
import xlwings as xw


def add_button(sheet, macro_name, caption, top=50, left=50): 
    button = sheet.api.Buttons().Add(left, top, 100, 30)
    button.OnAction = macro_name 
    button.Text = caption 
    
def add_note():
    return 
                
if __name__ == "__main__":
    all_students = {}
    read_students(all_students, "../Test/KCStudents.txt", "KC") 
    read_students(all_students, "../Test/MathStudents.txt", "Math") 
    read_students(all_students, "../Test/ReadingStudents.txt", "Reading") 
    csv_filepath = "../OutputFiles/students_output.csv"
    # create_csv(all_students, csv_filepath) 
    sv_filepath = "../OutputFiles/students_output.csv" 
    excel_filepath = "../OutputFiles/student_list.xlsx"
    kc_excelpath = "../OutputFiles/kc_students.xlsx"
    paper_excelpath = "../OutputFiles/paper_students.xlsx"
    
    df = pd.read_csv(csv_filepath) 
    
   
    # create new excel sheets 
    # wb = xw.Book() 
    # kc_wb = xw.Book() 
    # paper_wb = xw.Book()
    
    # uncomment if excel sheet is already generated 
    wb = xw.Book(excel_filepath) 
    kc_wb = xw.Book(kc_excelpath)
    paper_wb = xw.Book(paper_excelpath)
    
    add_names_to_main_sheet( # add student names to main sheet of excel sheet
        all_students=all_students,
        sheet=wb.sheets[0],
        title="All Students"
    )
    add_names_to_main_sheet(
        all_students=all_students,
        sheet=kc_wb.sheets[0],  # add student names to sheet 1 of kc excel sheet
        filter_func=lambda s: s.kc,
        title="KC Students"
    )
    add_names_to_main_sheet(
        all_students=all_students,
        sheet=paper_wb.sheets[0],  # add student names to sheet 1 paper students
        filter_func=lambda s: s.kc == False,
        title="Paper Students"
    )
    
    generateSheets(all_students, kc_wb.sheets, paper_wb.sheets) 
    
    sortSheets(kc_wb) 
    sortSheets(paper_wb) 
    
    add_hyper_links_to_main_sheet(wb, kc_wb, paper_wb) 
    
    
    
    # Need to implement still 
    # [O] - separate kc students from paper students
    # [O] - create tabs for kc students in the kc spreadsheet 
    # [O] - create tabs for paper students in the paper spreadsheet
    # [O] - create links to correct tab from main page 
    # students can not be in both paper and kc 
    
    
    # implement a Add Note feature in main page where you can add a note to the student's page without actually going to the tab
    # can specify if its a math or reading note  
    # will automatically add the date from when the note is being written 
    # show X most recent notes on main page (with being minimizable)
    # color code student names (orange for kc students) 
    # grey out the add note function if the student is not a math student or if not a reading student (can only add a note if they have that subject)
    
   
    
    
 
    

    kc_wb.save(kc_excelpath)
    paper_wb.save(paper_excelpath) 
    wb.save(excel_filepath)
    
    