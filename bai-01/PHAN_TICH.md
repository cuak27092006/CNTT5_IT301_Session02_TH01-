 1. Input và Output của từng chức năng
 Chức năng 1: Xem danh sách và tổng tiền thu hộ
- **Đầu vào:** Danh sách các đơn giao hàng.
- **Kết quả:** Hiển thị từng đơn theo số thứ tự, đồng thời tính và in tổng số đơn cùng tổng tiền thu hộ của tất cả đơn hàng.
- **Trường hợp lỗi:** Nếu danh sách không có đơn nào, in `Danh sách đơn đang trống.`.
 Chức năng 2: Thêm đơn hàng mới
- **Đầu vào:** Mã đơn hàng, tên người nhận, tên quận và số tiền thu hộ (dữ liệu nhập vào dạng chuỗi).
- **Kết quả:** Loại bỏ khoảng trắng ở hai đầu mã đơn và chuyển mã thành chữ in hoa. Sau đó thêm đơn vào cuối danh sách, in `Đã thêm đơn <MÃ>. Hiện có <n> đơn.`
- **Trường hợp lỗi:** Nếu mã đơn bị trống, bị trùng (kể cả khác chữ hoa, chữ thường), tên người nhận hoặc quận bị bỏ trống, tiền thu hộ không phải số nguyên không âm (số âm, số thập phân hoặc chữ), hàm `add_order` phát sinh `ValueError` với nội dung phù hợp. `main.py` in `Lỗi: <thông báo>` và không làm thay đổi danh sách đơn hàng.
 Chức năng 3: Tra cứu đơn theo mã
- **Đầu vào:** Mã đơn hàng cần tìm.
- **Kết quả:** Chuẩn hóa mã bằng cách bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa. Sau đó duyệt danh sách từ đầu, gặp mã cần tìm thì dừng lại và in `Tìm thấy: <đơn> (đã so sánh <k> mã).`
- **Trường hợp lỗi:** Mã nhập bằng chữ thường hoặc có khoảng trắng vẫn được tìm kiếm bình thường. Nếu không tìm thấy, in `Không tìm thấy đơn <MÃ> (đã so sánh <n> mã).`
 Chức năng 4: Đếm đơn hàng theo quận
- **Đầu vào:** Tên quận cần thống kê.
- **Kết quả:** Duyệt danh sách và đếm số đơn thuộc quận được nhập, không phân biệt chữ hoa hay chữ thường. In `Quận <tên> có <k> đơn.`
- **Trường hợp lỗi:** Nếu tên quận bị bỏ trống, in `Lỗi: Quận không được để trống`.
 Menu chính
- **Đầu vào:** Chuỗi lựa chọn của người dùng.
- **Kết quả:** Chọn từ 1 đến 4 để thực hiện chức năng tương ứng. Nếu chọn 5, in `Đã lưu ca làm việc. Tạm biệt!` rồi kết thúc chương trình.
- **Trường hợp lỗi:** Nếu nhập chữ, số thập phân, số ngoài phạm vi 1 đến 5 hoặc nhấn Enter khi chưa nhập, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hiển thị lại menu. Chương trình không bị dừng đột ngột.
 2. Luồng hoạt động của chương trình
- **Bước 1:** Gọi `make_orders()` để tạo danh sách các đơn hàng mẫu ban đầu.
- **Bước 2:** Sử dụng vòng lặp `while True`, gọi `show_menu()` để hiển thị chức năng và nhận lựa chọn.
- **Bước 3:** Kiểm tra lựa chọn để gọi chức năng tương ứng:
  - `1`: Gọi `show_orders(orders)` để xem danh sách và tổng tiền thu hộ.
  - `2`: Gọi `add_menu(orders)` để thêm đơn mới.
  - `3`: Gọi `find_menu(orders)` để tra cứu đơn hàng.
  - `4`: Gọi `district_menu(orders)` để thống kê đơn theo quận.
  - `5`: In thông báo kết thúc và thoát vòng lặp.
- Nếu nhập không đúng, chương trình thông báo lỗi và tiếp tục quay lại menu chính.
 3. Số lần so sánh khi tra cứu đơn hàng
Với danh sách gồm 5 đơn hàng mẫu:
- Mã `GH1001` nằm ở đầu danh sách: cần 1 lần so sánh.
- Mã `GH1005` nằm ở cuối danh sách: cần 5 lần so sánh.
- Mã `GH9999` không tồn tại: cần 5 lần so sánh.
Với danh sách có n đơn:
- **Trường hợp tốt nhất:** Mã cần tìm nằm ở vị trí đầu tiên, chỉ cần 1 lần so sánh.
- **Trường hợp xấu nhất:** Mã nằm cuối danh sách hoặc không tồn tại, phải kiểm tra đủ n đơn.
 4. Độ phức tạp Big-O của các chức năng
- **Chức năng 1 – Xem danh sách và tổng thu hộ:** Độ phức tạp **O(n)** vì cần duyệt toàn bộ n đơn để hiển thị thông tin và cộng tổng tiền.
- **Chức năng 2 – Thêm đơn mới:** Độ phức tạp **O(n)** vì phải kiểm tra lần lượt các đơn hiện có để tránh trùng mã trước khi thêm đơn mới.
- **Chức năng 3 – Tra cứu đơn:** Độ phức tạp **O(n)** trong trường hợp xấu nhất vì phải tìm kiếm tuần tự từ đầu đến cuối danh sách.
- **Chức năng 4 – Đếm đơn theo quận:** Độ phức tạp **O(n)** vì phải kiểm tra tất cả n đơn để xác định những đơn thuộc quận cần tìm.