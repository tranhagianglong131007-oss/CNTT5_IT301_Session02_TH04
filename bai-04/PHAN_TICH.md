# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) |str | in ra bảng doanh số | bảng doanh số rỗng |
| 2 (2 thao tác) | thông tin nhân viên (str, int) | thêm thành công | nhập thông tin sai kiểu dữ liệu |
| 3 | doanh số  |cao nhất thấp nhất | lỗi kiểu dữ liệu |
| 4 (2 thống kê) |str |in ra doanh số  | lỗi kiểu dwxc liệu |
| Menu chính, menu phụ | str | menu chức năng | |



## 2. Luồng chương trình
1. Khởi tạo: Gọi make_staff() tạo bản sao danh sách 5 nhân viên mẫu (staff).
2. Vòng lặp menu chính (while True):
   - Hiển thị menu và đọc choice.
   - "1" (Xem bảng): Bảng rỗng thì in Chưa có nhân viên nào.; ngược lại đọc sub_choice, in bảng gốc (1) hoặc bảng xếp hạng giảm dần (2).
   - "2" (Cập nhật): Đọc sub_choice, nhập mã nhân viên (và doanh số nếu chọn 1), gọi hàm cập nhật staff; nếu có ValueError thì in Lỗi: thông báo. và giữ nguyên bảng.
   - "3" (Cao nhất, thấp nhất): Bảng rỗng thì in Chưa có nhân viên nào.; ngược lại gọi best_and_worst(staff) và in 2 dòng kết quả.
   - "4" (Thống kê): Bảng rỗng thì in Chưa có nhân viên nào.; ngược lại đọc sub_choice để đếm đạt KPI 1) hoặc tính trung bình định dạng dấu phẩy (2).
   - "5" (Thoát): In Đã chốt bảng doanh số. Tạm biệt! và dừng vòng lặp.
   - Khác: In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..
## 3. Xếp hạng: sort() hay sorted()
- So sánh:
  - staff.sort(...): Sắp xếp tại chỗ (in-place), làm thay đổi thứ tự bảng staff gốc, bộ nhớ phụ **$O(1).
  - sorted(staff, ...): Trả về danh sách mới đã sắp xếp, giữ nguyên thứ tự bảng staff gốc, bộ nhớ phụ O(n).
- Chọn sorted():
  1. Bảng staff gốc dùng để chấm công nên không được thay đổi thứ tự khi xem xếp hạng.
  2. Thuật toán Timsort của sorted() có tính ổn định (stable), nên khi doanh số bằng nhau, thứ tự đứng trước trong bảng gốc vẫn được giữ nguyên.
## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt |O(n) |O(1) |
| Sắp xếp rồi lấy đầu, cuối |O(nlogn) |O(n) |

