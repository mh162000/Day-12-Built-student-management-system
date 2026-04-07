students = []   # create empty list to store all students

for i in range(3):   
    name = input("Enter name: ")   
    marks = int(input("Enter marks: "))   
    
    student = {   
        "name": name,     
        "marks": marks    
    }
    
    students.append(student)   

# print all students
for s in students:   
    print(s["name"], ":", s["marks"])   

# find top student
top_name = ""     
top_marks = 0     

for s in students:   
    if s["marks"] > top_marks:   
        top_marks = s["marks"]   
        top_name = s["name"]     

print("Top student:", top_name)   
print("Marks:", top_marks)