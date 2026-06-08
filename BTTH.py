def main():
    students_list = [{
        'student_id': 'SV001',
        'student_name': 'Nguyễn Văn A',
        'Math_score': 8.5,
        'Physics_score': 7.0,
        'Chemistry_score': 9.0,
        'Average_score': 8.17,
        'Academic_ranking': 'Giỏi'
    }]
    
    def print_students():
        print('\n========== Hiển thị danh sách sinh viên ============')
        # Toàn bộ khối if/else này đã được lùi vào trong (nhấn Tab)
        if not students_list:
            print("Danh sách đang trống!")
        else:
            print("-" * 105)
            print(f"| {'Mã SV':<8} | {'Tên sinh viên':<20} | {'Toán':<6} | {'Vật lý':<8} | {'Hóa':<5} | {'Điểm Trung Bình':<15} | {'Xếp loại':<10} |")
            print("-" * 105)
            for sv in students_list:
                print(f"| {sv['student_id']:<8} | {sv['student_name']:<20} | {sv['Math_score']:<6} | {sv['Physics_score']:<8} | {sv['Chemistry_score']:<5} | {sv['Average_score']:<15} | {sv['Academic_ranking']:<10} |")
            print("-" * 105)
            
    def add_students():
        print('\n========== Thêm sinh viên mới ============')
        student_id = input('Nhập mã sinh viên: ')
        student_name = input('Nhập tên sinh viên: ')
        Math_score = float(input('Nhập điểm môn toán: '))
        Physics_score = float(input('Nhập điểm môn vật lý: '))
        Chemistry_score = float(input('Nhập điểm môn hóa: '))
        Average_score = (Math_score + Physics_score + Chemistry_score) / 3
        Average_score = int(Average_score * 100) / 100
        if Average_score < 5.0:
            Academic_ranking = 'Yếu'
        elif Average_score < 7.0:
            Academic_ranking = 'Trung bình'
        elif Average_score < 8.0:
            Academic_ranking = 'Khá'
        else:
            Academic_ranking = 'Giỏi'
        new_student = {
            'student_id': student_id,
            'student_name': student_name,
            'Math_score': Math_score,
            'Physics_score': Physics_score,
            'Chemistry_score': Chemistry_score,
            'Average_score': Average_score,
            'Academic_ranking': Academic_ranking
        }
        students_list.append(new_student)
        print(f"\n=> Thêm thành công sinh viên {student_name} (Mã: {student_id}) vào danh sách!")
    while True:
        choice = input('''
============ Quản lý sinh viên ============
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát
===========================================
Nhập lựa chọn: ''').strip()
        
        match choice:
            case '1':
                print_students()
            case '2':
                add_students()              
            # case '3':             
            # case '4':              
            # case '5':           
            # case '6':
            # case '7':
            case '8':
                print('Thoát chương trình!!! Hẹn gặp lại.')
                break  
            case _:
                print('Vui lòng nhập lại lựa chọn!!!')

main()