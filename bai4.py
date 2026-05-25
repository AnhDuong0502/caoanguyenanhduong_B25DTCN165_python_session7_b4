total_forms = int(input("Nhập số lượng phiếu đăng ký: "))

if total_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:

    for i in range(total_forms):

        register_data = input(f"\nNhập phiếu đăng ký thứ {i + 1}: ")

        register_info = register_data.split('|')

        if len(register_info) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = register_info[0].strip().title()

        course_name = register_info[1].strip().title()

        student_id = register_info[2].strip().upper()

        email = register_info[3].strip().lower()

        if '@' not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = (
            student_id +
            "_" +
            course_name.upper().replace(' ', '-')
        )

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")

        print(f"Học viên     : {student_name}")

        print(f"Khóa học     : {course_name}")

        print(f"Mã học viên  : {student_id}")

        print(f"Email        : {email}")

        print(f"Mã xác nhận  : {confirm_code}")