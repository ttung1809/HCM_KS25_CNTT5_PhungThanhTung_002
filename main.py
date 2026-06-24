from utils.validate import (
    input_empty_string,
    is_duplicate_id,
    input_score
)
class Student():
    def __init__(self,id,name,theory_score,practice_score,assignment_score):
        self.__id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score
        self.average_score = self._calculate_average()
        self.classify = self._classify_academic()

    @property
    def id(self):
        return self.__id
    
    def _calculate_average(self):
        return (self.theory_score * 0.4) + (self.practice_score * 0.4) + (self.assignment_score * 0.2)
    
    def _classify_academic(self):
        avg_score = self.average_score

        if avg_score < 5.0:
            return 'Yếu'
        
        if avg_score >= 5.0 and avg_score < 6.5:
            return 'Trung bình'
        
        if avg_score >= 6.5 and avg_score < 8.0:
            return 'Khá'
        
        return 'Giỏi'   
     
class StudentManager():
    def __init__(self):
        self.students = [
            Student("S01","Phùng Thanh Tùng",8.6,9.2,9.5),
            Student("S02","Nguyễn Ngô Quốc Thịnh",8.2,7.3,6.6),
            Student("S03","Ngô Quốc Anh",7.3,2.5,5.2),
            Student("S04","Đàm Viết Ưng",5.5,5.6,5.7)
        ]

    def add_student(self):
        while True:
            student_id = input_empty_string("Nhập ID sinh viên: ")
            if is_duplicate_id(student_id,self.students):
                print(f"ID {student_id} đã tồn tại trên hệ thống")
                continue
            break
        name = input_empty_string("Nhập họ tên sinh viên: ")
        theory_score = input_score("Nhập điểm lý thuyết: ")
        practice_score = input_score("Nhập điểm thực hành: ")
        assignment_score = input_score("Nhập điểm bài tập: ")
        
        new_student = Student(student_id,name,theory_score,practice_score,assignment_score)
        self.students.append(new_student)

        print(f"Thêm thành công sinh viên có ID: {student_id}!")
    
    def show_student(self,student):
        print(f"{student.id:<15} | {student.name:<25} | {student.theory_score:<15,.2f} | {student.practice_score:<15,.2f} | {student.assignment_score:<15,.2f} | {student.average_score:<15,.2f} | {student.classify}")

    def show_all(self):
        if len(self.students) == 0:
            print("Danh sách sinh viên trống!")
            return
        print(f"{'ID':<15} | {'Họ tên':<25} | {'Điểm lý thuyết':<15} | {'Điểm thực hành':<15} | {'Điểm bài tập':<15} | {'Điểm tổng kết':<15} | {'Học lực':<15}")
        print("-"*125)
        for student in self.students:
            self.show_student(student)
        print("-"*125)
        
    def update_student(self):
        if len(self.students) == 0:
            print("Danh sách sinh viên trống!")
            return
        
        student_id = input_empty_string("Nhập ID sinh viên: ")
        for student in self.students:
            if student_id.strip().upper() == student.id.strip().upper():
                theory_score = input_score("Nhập điểm lý thuyết: ")
                practice_score = input_score("Nhập điểm thực hành: ")
                assignment_score = input_score("Nhập điểm bài tập: ")

                student.theory_score = theory_score
                student.practice_score = practice_score
                student.assignment_score = assignment_score
                student.average_score = student._calculate_average()
                student.classify = student._classify_academic()

                print(f"Cập nhật thành công dữ liệu của sinh viên có ID: {student_id}")
                return
            
        print(f"Không tìm thấy ID: {student_id}!")
    
    def delete_student(self):
        if len(self.students) == 0:
            print("Danh sách sinh viên trống!")
            return

        student_id = input_empty_string("Nhập ID sinh viên: ")

        for student in self.students:
            if student_id.strip().upper() == student.id.strip().upper():
                while True:
                    user_choice = input(f"Bạn có chắc muốn xoá sinh viên có ID: {student_id}?(y/n): ")
                    if user_choice.strip().upper() == 'Y':
                        self.students.remove(student)
                        print(f"Đã xoá thành công sinh viên có ID: {student_id}!")
                        return
                    elif user_choice.strip().upper() == 'N':
                        print("Người dùng chọn thoát. Quay về menu.")
                        return 
                    else:
                        print("Lựa chọn không hợp lệ!")
                        continue
        print(f"Không tìm thấy ID: {student_id}!")

    def search_student(self):
        if len(self.students) == 0:
            print("Danh sách sinh viên trống!")
            return
        
        student_name = input_empty_string("Nhập tên sinh viên: ")
        first = False

        for student in self.students:
            
            if student_name.strip().upper() in student.name.strip().upper():
                if not first:
                    first = True
                    print("-"*120)
                self.show_student(student)
        print("-"*125)
        
        if not first:
            print(f"Không tìm thấy sinh viên có tên: {student_name}")
            
def show_menu():
    print(" MENU ".center(50,"="))
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm sinh viên mới")
    print("3. Cập nhật điểm sinh viên")
    print("4. Xoá sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Thoát")

def main():
    student = StudentManager()

    while True:
        show_menu()
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print("Lựa chọn không hợp lệ!")
            continue
        match(choice):
            case 1:
                student.show_all()
            case 2:
                student.add_student()
            case 3:
                student.update_student()
            case 4:
                student.delete_student()
            case 5:
                student.search_student()
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!")
                break
if __name__ == "__main__":
    main()