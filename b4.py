# (1) Phân tích & Đề xuất giải pháp
# Phân tích Input/Output: Input người dùng nhập là kiểu gì? Cần xử lý ra sao?
# input: nhập số lượng nhân sự bằng input là kiểu str rồi ép kiểu dữ liệu int
# output: không hợp lệ -> báo lỗi, hợp lệ -> báo thành công
# Đề xuất 2 giải pháp để tạo vòng lặp bắt nhập lại (validation loop).
# giải pháp 1: while true
# giải pháp 2: while check = False
# Lập bảng so sánh hai giải pháp theo tiêu chí:
#                                   giải pháp 1             giải pháp 2
# Độ ngắn gọn của code              ngắn hơn                dài hơn 1 chút
# Mức độ dễ hiểu đối với người đọc  đơn giản, hơi khó hiểu  tạo thêm biến, gần nn tự nhiên hơn
# (gần với ngôn ngữ tự nhiên)
# Chốt lựa chọn: Giải pháp nào bạn chọn? Giải thích lý do.
# dùng giải pháp 1, vì ngắn gọn, có thể dùng với break để dễ kiểm tra 


# (2) Triển khai code
# Viết source code Python hoàn chỉnh theo giải pháp đã chọn.
# Xử lý triệt để các trường hợp: số âm, số 0, và số dương hợp lệ.
# Code phải sạch sẽ, có comment và sử dụng tên biến rõ ràng.
print('--- HỆ THỐNG BÁO NHÂN SỰ MỚI')
while True:
    input_user = int(input('Vui lòng nhập số lượng nhân sự mới trong tháng này: '));

    if (input_user > 0):
        print(f'[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {input_user} nhân sự mới! \n')
        break

    print('[Lỗi] Số lượng không hợp lệ! Vui lòng nhập 1 con số lớn hơn 0. \n')

print('--- CHƯƠNG TRÌNH KẾT THÚC ---')
