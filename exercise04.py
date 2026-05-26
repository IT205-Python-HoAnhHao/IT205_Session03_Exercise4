#input:
# số lượng nhân sự mới nhập vào (kiểu số nguyên Int)
# đk hợp lệ: số lượng phải là số nguyên lớn hơn 0 (>0)

# #output:
# nếu nhập sai(<=0): in ra thông báo lỗi và bắt nhập lại lập tức
# nếu nhập đúng(>0): in ra thông báo thành công và dừng chương trình


#Đề xuất 2 giải pháp để tạo vòng lặp bắt nhập lại (validation loop):
#giải pháp 1: dùng vòng lặp kiểm tra điều kiện ngay từ đầu (while so_luong <= 0)
#giải pháp 2: dùng vòng lặp vô hạn kếp hợp lệnh thoát (while True + break)


# so sánh 2 phải pháp
# giải pháp 1:
# độ ngắn gọn của code : dài hơn một chút vì phải viết câu lệnh nhập dữ liệu ở nhiều nơi
# mức độ dễ: Rất dễ hiểu, nhìn vào điều kiện là biết ngay vòng lặp sẽ chạy khi nào.

# giải pháp 2: 
# độ ngắn gọn của code: Ngắn gọn hơn, câu lệnh nhập dữ liệu chỉ cần viết đúng 1 lần.
# mức độ dễ hiểu : khó hiểu hơn, phải đọc sâu vào bên trong vòng lặp mớii biết khi nào nó dừng.

# chốt lựa chọn: lựa chọn giải pháp 2 (while True + break)
# vì giải pháp này giúp code ngắn gọn, không bị lặp lại các câu lệnh dữ liệu



# Triển khai code
print("---Hệ thống khai báo nhân sự mới-----")

while True: 
    so_luong = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if so_luong <= 0:
        print("Lỗi: số lượng ko hợp lệ> vui lòng nhập lại số lớn hơn 0!")
    else:
        print("Thành công: đã ghi nhận yêu cầu cấp phát tài sản cho nhân sự mới!")
        break
print("Chương trình kết thúc--------------------")