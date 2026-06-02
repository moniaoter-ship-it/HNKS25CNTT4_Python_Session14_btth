grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")

    for student in book:
        math = student["info"][0]
        english = student["info"][1]
        avg = (math + english) / 2

        print(
            student["id"],
            "|",
            student["name"],
            "|",
            math,
            "|",
            english,
            "|",
            round(avg, 2)
        )

def add_student(book):
    student_id = input("Nhập mã học sinh: ")

    for student in book:
        if student["id"] == student_id:
            print("Lỗi: Mã học sinh đã tồn tại!")
            return

    name = input("Nhập tên học sinh: ")
    math = float(input("Nhập điểm Toán: "))
    english = float(input("Nhập điểm Anh: "))

    student = {
        "id": student_id,
        "name": name,
        "info": (math, english)
    }

    book.append(student)

    print("Thêm học sinh thành công!")

def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ")

    for student in book:
        if student["id"] == student_id:
            math = float(input("Nhập điểm Toán mới: "))
            english = float(input("Nhập điểm Anh mới: "))

            # Tạo tuple mới
            student["info"] = (math, english)

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy học sinh!")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ")

    for student in book:
        if student["id"] == student_id:
            book.remove(student)

            print("Xóa thành công!")
            return

    print("Không tìm thấy học sinh!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm")
        print("2. Thêm học sinh")
        print("3. Cập nhật điểm")
        print("4. Xóa học sinh")
        print("5. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            display_grades(grade_book)

        elif choice == "2":
            add_student(grade_book)

        elif choice == "3":
            update_scores(grade_book)

        elif choice == "4":
            delete_student(grade_book)

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")

main()