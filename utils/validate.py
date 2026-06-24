def input_empty_string(message):
    while True:
        value = input(message)
        if value != "":
            return value
        print("Không được để trống!")

def is_duplicate_id(id_input,students):
    for student in students:
        if id_input.strip().upper() == student.id.strip().upper():
            return True
    return False

def input_score(message):
    while True:
        try:
            num_input = float(input(message))
        except ValueError:
            print("Giá trị nhập vào không hợp lệ!")
            continue
        if num_input < 0 or num_input > 10:
            print("Điểm nhập vào phải từ 0-10!")
            continue
        return num_input
str = "cc "
str.strip