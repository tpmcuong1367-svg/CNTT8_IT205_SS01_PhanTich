branch_count = int(input("Nhập số lượng chi nhánh: "))

CLASSES_PER_BRANCH = 2
print("\n--- BẮT ĐẦU ĐÁNH GIÁ SĨ SỐ ---")
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")
    for classroom in range(1, CLASSES_PER_BRANCH + 1):
        while True:
            student_attendance = int(input(f"  Nhập số học viên đi học của lớp {classroom}: "))
            
            if student_attendance >= 0:
                break 
            else:
                print("  => Số học viên không hợp lệ. Vui lòng nhập lại.")
        if student_attendance == 0:
            print("  => Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif student_attendance >= 20:
            print(f"  => Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")
        else:
            print(f"  => Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi")

print("\n--- HỆ THỐNG HOÀN THÀNH KIỂM TRA ---")