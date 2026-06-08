students = [
    {
        'id': 'SV001',
        'fullname': 'Nguyen Van A',
        'toan_score': 8.5,
        'ly_score': 7.0,
        'hoa_score': 9.0,
        'avg': 8.17,
        'rank': 'Giỏi'
    }
]


def print_students():
    if not students:
        print('Chưa có sinh viên nào.')
        return

    print('------------Danh sách sinh viên------------')
    print(f"{'Mã SV':<7}|{'Họ tên':<20}|{'Toán':<6}|{'Lý':<6}|{'Hóa':<6}|{'TB':<6}|{'Xếp hạng':<10}")
    for student in students:
        print('{id:<7}|{fullname:<20}|{toan_score:<6.1f}|{ly_score:<6.1f}|{hoa_score:<6.1f}|{avg:<6.2f}|{rank:<10}'.format_map(student))


def find_student_by_id(student_id):
    for student in students:
        if student['id'] == student_id:
            return student
    return None


def add_student():
    new_id = input('Nhập mã sinh viên: ').strip().upper()
    if find_student_by_id(new_id) is not None:
        print('Mã sinh viên đã tồn tại!')
        return

    new_name = input('Nhập tên sinh viên: ').strip()
    try:
        new_toan = float(input('Nhập điểm toán: ').strip())
        new_ly = float(input('Nhập điểm lý: ').strip())
        new_hoa = float(input('Nhập điểm hóa: ').strip())
    except ValueError:
        print('Điểm phải là số.')
        return

    if not all(0 <= score <= 10 for score in (new_toan, new_ly, new_hoa)):
        print('Điểm không hợp lệ. Vui lòng nhập từ 0 đến 10.')
        return

    avg = (new_toan + new_ly + new_hoa) / 3
    if avg >= 8:
        rank = 'Giỏi'
    elif avg >= 7:
        rank = 'Khá'
    elif avg >= 5:
        rank = 'Trung bình'
    else:
        rank = 'Yếu'

    students.append({
        'id': new_id,
        'fullname': new_name,
        'toan_score': new_toan,
        'ly_score': new_ly,
        'hoa_score': new_hoa,
        'avg': round(avg, 2),
        'rank': rank
    })
    print('Thêm sinh viên thành công!')


def update_student():
    id_check = input('Nhập mã sinh viên cần cập nhật: ').strip().upper()
    student = find_student_by_id(id_check)
    if student is None:
        print('Không tìm thấy mã sinh viên.')
        return

    try:
        new_toan = float(input(f'Nhập điểm toán mới cho {student["fullname"]}: ').strip())
        new_ly = float(input(f'Nhập điểm lý mới cho {student["fullname"]}: ').strip())
        new_hoa = float(input(f'Nhập điểm hóa mới cho {student["fullname"]}: ').strip())
    except ValueError:
        print('Điểm phải là số.')
        return

    if not all(0 <= score <= 10 for score in (new_toan, new_ly, new_hoa)):
        print('Điểm không hợp lệ. Vui lòng nhập từ 0 đến 10.')
        return

    avg = (new_toan + new_ly + new_hoa) / 3
    if avg >= 8:
        rank = 'Giỏi'
    elif avg >= 7:
        rank = 'Khá'
    elif avg >= 5:
        rank = 'Trung bình'
    else:
        rank = 'Yếu'

    student['toan_score'] = new_toan
    student['ly_score'] = new_ly
    student['hoa_score'] = new_hoa
    student['avg'] = round(avg, 2)
    student['rank'] = rank
    print('Cập nhật sinh viên thành công!')


while True:
    choice = input('''
-------Quản lý sinh viên--------
1. Hiển thị sinh viên
2. Thêm sinh viên
3. Cập nhật điểm sinh viên
8. Thoát
Nhập lựa chọn của bạn (1-8): ''').strip()
    match choice:
        case '1':
            print_students()
        case '2':
            add_student()
        case '3':
            update_student()
        case '8':
            print('Thoát chương trình.')
            break
        case _:
            print('Lựa chọn không hợp lệ!')
