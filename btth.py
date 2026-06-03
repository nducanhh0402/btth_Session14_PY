grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<7} | {'Tên Học Sinh':<15} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB':<5}")
    print("-" * 60)
    for student in book:
        math, eng = student['info']
        dtb = (math + eng) / 2
        print(f"{student['id']:<7} | {student['name']:<15} | {math:<9} | {eng:<8} | {dtb:<5.2f}")
    print("-" * 60)

def add_student(book):
    while True:
        check = False
        student_id = input("Nhập mã sinh viên: ")
        for student in book:
            if student['id'] == student_id:
                print("Mã sinh viên đã tồn tại. Vui lòng nhập mã khác.")
                check = True
                break
        if not check:
            break
            
    input_name = input("Nhập tên sinh viên: ")
    input_math = input("Nhập điểm toán: ")
    input_eng = input("Nhập điểm anh: ")
    new_student = {
        "id": student_id,
        "name": input_name,
        "info": (float(input_math), float(input_eng))
    }
    book.append(new_student)
    print("Hồ sơ học sinh đã được thêm thành công.")

def update_grades(grade_book):
    student_id = input("Nhập mã sinh viên cần cập nhật điểm: ")
    for student in grade_book:
        if student['id'] == student_id:
            new_math = float(input("Nhập điểm toán mới: "))
            new_eng = float(input("Nhập điểm anh mới: "))
            student['info'] = (new_math, new_eng)
            print("Điểm số đã được cập nhật thành công.")
            return
    print("Không tìm thấy sinh viên với mã đã nhập.")

def delete_student(grade_book):
    student_id = input("Nhập mã sinh viên cần xóa: ")
    for i, student in enumerate(grade_book):
        if student['id'] == student_id:
            grade_book.pop(i)
            print("Hồ sơ học sinh đã được xóa thành công.")
            return
    print("Không tìm thấy sinh viên với mã đã nhập.")

while True:
    choice = input('''=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5):
''')
    match choice:
        case '1':
            display_grades(grade_book)
        case '2':
            add_student(grade_book)
        case '3':
            update_grades(grade_book)
        case '4':
            delete_student(grade_book)
        case '5':
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại (1-5).")