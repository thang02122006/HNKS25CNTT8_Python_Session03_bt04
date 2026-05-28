#input: số lượng nhân sự 
#ouput nếu nhập sai phải in lỗi và nhập lại còn đúng thì in thành công
# cách làm: dùng meenbj đề while tạo 1 biến ở ngoài và gán bằng 0 if ở bên trong while có nhiệm vụ check nếu nhập đúng lớn hơn 0 thì vòng lặp sẽ dừng
# còn nhập bé hơn 0 thì vòng lặp váo lỗi nhưng vẫn xđúng với đk while nên vẫn chạy tiếp
print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
# Khởi tạo giá trị ban đầu không hợp lệ
new_employee_count = 0
while new_employee_count <= 0:
    new_employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if new_employee_count <= 0:
        print(" Số lượng không hợp lệ!")
        print("Vui lòng nhập một con số lớn hơn 0.")
print(f" Đã ghi nhận yêu cầu cấp phát tài sản cho "f"{new_employee_count} nhân sự mới!"
)
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")