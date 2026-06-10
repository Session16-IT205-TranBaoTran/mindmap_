# TỔNG QUAN CÁC HÀM XỬ LÝ CHUỖI & LIST TRONG PYTHON
# │
# ├── 1. XỬ LÝ CHUỖI (STRING PROCESSING)
# │   ├── Đặc tính cốt lõi
# │   │   └── Tính bất biến (Immutable): Không thể sửa đổi vùng nhớ gốc, phải gán lại biến để lưu giá trị mới
# │   ├── Các hàm chuẩn hóa dữ liệu
# │   │   ├── .strip(): Loại bỏ khoảng trắng thừa ở hai đầu chuỗi
# │   │   ├── .title(): Viết hoa chữ cái đầu tiên của mỗi từ
# │   │   └── .lower() / .upper(): Chuyển toàn bộ chuỗi thành chữ thường / chữ hoa
# │   ├── Các hàm tìm kiếm & Thay thế
# │   │   ├── .count(sub): Đếm số lần xuất hiện của chuỗi con
# │   │   └── .replace(old, new): Thay thế cụm chuỗi cũ bằng cụm chuỗi mới
# │   └── Kỹ thuật nâng cao
# │       └── Cơ chế liên hoàn (Method Chaining): Gọi liên tiếp nhiều phương thức trên một dòng (Ví dụ: text.strip().title())
# │
# ├── 2. XỬ LÝ DANH SÁCH (LIST PROCESSING)
# │   ├── Bản chất cấu trúc
# │   │   └── Mảng động (Dynamic Array): Lưu trữ tuần tự các tham chiếu phần tử
# │   ├── Các hàm đại số & Thống kê (Độ phức tạp O(n))
# │   │   ├── max(data_list): Tìm và trả về phần tử có giá trị lớn nhất
# │   │   └── min(data_list): Tìm và trả về phần tử có giá trị nhỏ nhất
# │   ├── Khử trùng lặp dữ liệu
# │   │   ├── Phương pháp thủ công: Dùng vòng lặp + "if item not in new_list" -> Đẩy độ phức tạp lên O(n^2), gây quá tải
# │   │   └── Giải pháp tối ưu: Ép kiểu set(data_list) dựa trên cấu trúc Hash table (Độ phức tạp O(n)), nhưng không bảo toàn thứ tự
# │   ├── Thêm phần tử (Độ phức tạp O(1))
# │   │   └── .append(item): Thêm một phần tử nguyên vẹn vào vị trí cuối cùng của danh sách
# │   └── Sắp xếp dữ liệu (Giải thuật Timsort)
# │       ├── Đặc điểm Timsort: Lai giữa Merge Sort & Insertion Sort, có tính ổn định, độ phức tạp trung bình O(n log n)
# │       └── Phân biệt hai cơ chế sắp xếp:
# │           ├── .sort(): Phương thức nội tại, thay đổi trực tiếp tại chỗ (in-place), trả về None, tối ưu bộ nhớ
# │           └── sorted(): Hàm toàn cục, giữ nguyên danh sách gốc, trả về một danh sách mới đã sắp xếp
# │
# └── 3. BẪY LOGIC & LỖI THƯỜNG GẶP (COMMON PITFALLS)
#     ├── Lỗi xử lý chuỗi: Gọi hàm xử lý nhưng không gán ngược lại giá trị cho biến khiến dữ liệu gốc bị giữ nguyên
#     ├── Lỗi gán sai kết quả .sort(): Viết lệnh gán biến bằng list.sort() dẫn đến biến nhận giá trị None và mất dữ liệu
#     └── Lỗi Slicing vượt quá chỉ mục: Cú pháp list[start:end] không gây lỗi crash khi end vượt quá độ dài, nhưng cần check len() nếu nghiệp vụ yêu cầu chặt chẽ




















