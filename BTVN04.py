branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"Chi nhánh {branch}:")

    for classroom in range(1, 3):
        while True:
            student_count = int(input(f"Nhập số học viên lớp {classroom}: "))

            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue
            if student_count == 0:
                print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                break

            if student_count >= 20:
                print(f"Chi nhánh {branch} - Lớp {classroom}: " "Lớp học ổn định")
            else:
                print(f"Chi nhánh {branch} - Lớp {classroom}: " "Lớp cần được nhắc nhở theo dõi")
            break
            
""" 
1. Phân tích
input: Số lượng chi nhánh (int), số học viên (int)
output: trạng thái của từng lớp
- giải pháp: dùng vòng lặp for để duyệt từng chi nhánh và từng lớp, while để nhập laij dữ liệu, if/else để validate trạng thái lớp
"""            
