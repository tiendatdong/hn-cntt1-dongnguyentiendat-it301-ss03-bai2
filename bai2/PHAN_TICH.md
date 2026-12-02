# PHÂN TÍCH HỆ THỐNG FAHASA STOCK CLI

## 1. Phân tích Input/Output

### Chức năng 1: Xem kho sách

Input:

- Danh sách sách trong kho.

Output:

- Danh sách mã sách, tên sách, số lượng tồn và giá bán.
- Tổng số đầu sách.
- Tổng số cuốn.
- Tổng giá trị tồn kho.

### Chức năng 2: Nhập sách

Input:

- Mã sách.
- Tên sách nếu là sách mới.
- Giá bán nếu là sách mới.
- Số lượng nhập.

Output:

- Nếu mã đã tồn tại: cộng số lượng vào sách cũ.
- Nếu mã chưa tồn tại: thêm sách mới.
- Nếu dữ liệu không hợp lệ: thông báo lỗi.

Các trường hợp lỗi:

- Mã sách trống.
- Tên sách trống.
- Giá bán không phải số nguyên dương.
- Số lượng không phải số nguyên dương.
- Mã sách đã tồn tại khi thêm sách mới.

### Chức năng 3: Bán sách

Input:

- Mã sách.
- Số lượng bán.

Output:

- Số lượng tồn mới sau khi bán.

Các trường hợp lỗi:

- Mã sách không tồn tại.
- Số lượng bán không hợp lệ.
- Số lượng bán lớn hơn số lượng tồn.

### Chức năng 4: Top 3 sách tồn nhiều nhất

Input:

- Danh sách sách.

Output:

- Ba sách có số lượng tồn lớn nhất.
- Nếu số lượng bằng nhau thì giữ thứ tự ban đầu.

### Chức năng 5: Thoát

Output:

- Đã đóng sổ kho. Hẹn gặp lại!

## 2. Luồng chương trình

1. Khởi tạo danh sách sách bằng make_books().
2. Hiển thị menu chức năng.
3. Nhận lựa chọn từ người dùng.
4. Kiểm tra lựa chọn:
   - 1: Xem kho.
   - 2: Nhập sách.
   - 3: Bán sách.
   - 4: Xem Top 3.
   - 5: Thoát chương trình.
5. Nếu lựa chọn không hợp lệ, thông báo lỗi và hiển thị lại menu.
6. Lặp lại cho đến khi người dùng chọn 5.

## 3. Giải thích thuật toán Top 3

Không sắp xếp trực tiếp danh sách kho vì việc đó sẽ làm thay đổi thứ tự ban đầu của các đầu sách.

Sử dụng sorted() để tạo danh sách mới được sắp xếp theo số lượng tồn giảm dần.

Python sorted() là thuật toán sắp xếp ổn định nên các sách có số lượng tồn bằng nhau vẫn giữ nguyên thứ tự ban đầu.

Bộ nhớ phụ:

- O(n) vì sorted() tạo danh sách mới có tối đa n phần tử.

## 4. Phân tích độ phức tạp Big-O

Gọi n là số đầu sách trong kho.

| Chức năng                 | Độ phức tạp thời gian |
| ------------------------- | --------------------- |
| Xem kho sách              | O(n)                  |
| Nhập sách                 | O(n)                  |
| Bán sách                  | O(n)                  |
| Top 3 sách tồn nhiều nhất | O(n log n)            |

Giải thích:

- Xem kho: duyệt toàn bộ danh sách để in và tính tổng.
- Nhập sách: tìm mã sách bằng cách duyệt danh sách.
- Bán sách: tìm mã sách bằng cách duyệt danh sách.
- Top 3: sắp xếp danh sách bằng sorted(), có độ phức tạp O(n log n).

## 5. Kết luận

Chương trình đáp ứng các chức năng quản lý kho sách cơ bản:

- Xem danh sách kho.
- Nhập sách và cộng dồn số lượng.
- Bán sách và kiểm tra số lượng tồn.
- Tìm Top 3 sách tồn nhiều nhất.
- Thoát chương trình.

Chương trình kiểm tra dữ liệu đầu vào và bảo vệ số lượng tồn kho khỏi các thao tác không hợp lệ.
