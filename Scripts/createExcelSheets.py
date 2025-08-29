import xlwings as xw 


     
def generateSheets(all_students, kc_collection, paper_collection): 
    def create_sheet(student, collection, existing_names, group_name): 
        sheet_name = f"{student.last_name}, {student.first_name}"
        if sheet_name in existing_names:
            print(f"Sheet '{sheet_name}' already exists. Skipping.")
            return
        
        try: 
            sheet_name = student.last_name + ", " + student.first_name
            new_sheet = collection.add(sheet_name)
            new_sheet.range("A1").value = "Date"
            new_sheet.range("B1").value = "Math Notes" 
            new_sheet.range("C1").value = "Reading Notes"
        except Exception as e:
            print(f"Error: Could not generate a sheet for {group_name} student {student.first_name} {student.last_name}: {e}" )
    
    kc_existing_names = [sheet.name for sheet in kc_collection]
    paper_existing_names = [sheet.name for sheet in paper_collection]
    
    for student in all_students.values(): 
        if student.kc:    
            create_sheet(student, kc_collection, kc_existing_names, "kc")
        else: 
            create_sheet(student, paper_collection, paper_existing_names, "paper")
                

def add_names_to_main_sheet(all_students, sheet, filter_func=None, title="Student List"): 
    
    existing_sheet_names = [s.name for s in sheet.book.sheets]
    if title in existing_sheet_names and sheet.name != title:
        print(f"Sheet name '{title}' already exists. Skipping rename.")
    else:
        sheet.name = title
        
    sheet.range("A1").value = ["First Name", "Last Name"]

     # Use all students if no filter function is provided
    if filter_func is None:
        filtered_students = list(all_students.values())
    else:
        filtered_students = [s for s in all_students.values() if filter_func(s)]

    # Sort them alphabetically by last name (optional)
    filtered_students.sort(key=lambda s: s.last_name)

    # Write student names starting from row 2
    for idx, student in enumerate(filtered_students, start=2):
        
        sheet.range(f"A{idx}").value = student.first_name
        sheet.range(f"B{idx}").value = student.last_name
        if student.kc:  
            sheet.range(f"A{idx}").color = (255, 170, 51)
            sheet.range(f"B{idx}").color = (255, 170, 51)
        print(f"Adding {student.first_name} { student.last_name}")

def sortSheets(wb):
    sheets_list = list(wb.sheets)
    sorted_sheets = sorted(sheets_list[1:], key = lambda s: s.name) 
    
    first_sheet = sheets_list[0]
    # 1 is Main Page 
    for sheet in sorted_sheets: 
        sheet.api.Move(After=first_sheet.api)
        first_sheet = sheet 
        

def add_hyper_links_to_main_sheet(wb, kc_wb, paper_wb): 
    main_sheet = wb.sheets[0] 
    last_row = main_sheet.range("A1").end("down").row
    
    for row in range(2, last_row + 1): 
        first_name = main_sheet.range(f"A{row}").value
        last_name = main_sheet.range(f"B{row}").value
        if not first_name or not last_name:
            continue

        sheet_name = f"{last_name}, {first_name}"
        text_to_display = str(first_name)
        sub_address = f"'{sheet_name}'!A1"
        cell_address = main_sheet.range(f"A{row}")
            
        if sheet_name in [s.name for s in kc_wb.sheets]:
            collection = kc_wb 
        elif sheet_name in [s.name for s in paper_wb.sheets]:
            collection = paper_wb
        else:
            print(f"Sheet '{sheet_name}' not found in either workbook.")
            continue
        
        try: 
            main_sheet.api.Hyperlinks.Add(
                Anchor=cell_address.api,
                Address=collection.fullname,
                SubAddress=sub_address,
                TextToDisplay=text_to_display
            )
            print(f"Adding hyperlink to sheet {sheet_name} in {collection.fullname}")
            
        except Exception as e: 
            print(f"Could not add hyperlink for {first_name} {last_name}: {e}")