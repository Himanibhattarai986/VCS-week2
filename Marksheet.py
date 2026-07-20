names =[]
marks =[]

for i in range(1, 21):
    name = input(f"Student {i} name: ")
    mark = float(input(f"Marks: "))
    names.append(name)
    marks.append(mark)
    
print("MARKSHEET ")
print(f"{'Name':<20} {'Marks':<10} {'Grade'}")
print("-" * 40)

for i in range(20):
    name = names[i]
    mark = marks[i]
    if mark >= 90:
        grade = "Distinction"
    elif mark >= 75:
        grade = "First Division"
    elif mark >= 60:
        grade = "Second Division"
    elif mark >= 35:
        grade = "Third Division"
    else:
        grade = "Fail"
    print(f"{name:<20} {mark:<10} {grade}")
