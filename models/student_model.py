students = []
current_id = 1

def get_all_students():
    return students

def get_student_by_id(student_id):
    return next((stu for stu in students if stu["id"] == student_id), None)

def add_student(data):
    global current_id
    new_student = {
        "id": current_id,
        "name": data["name"],
        "roll": data["roll"],
        "grade": data["grade"]
    }
    students.append(new_student)
    current_id += 1
    return new_student

def update_student(student_id, data):
    student = get_student_by_id(student_id)
    if student:
        student["name"] = data.get("name", student["name"])
        student["roll"] = data.get("roll", student["roll"])
        student["grade"] = data.get("grade", student["grade"])
        return student
    return None

def delete_student(student_id):
    global students
    student = get_student_by_id(student_id)
    if student:
        students = [stu for stu in students if stu["id"] != student_id]
        return True
    return False
