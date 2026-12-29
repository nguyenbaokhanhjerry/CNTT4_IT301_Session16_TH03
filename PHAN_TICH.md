# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng      | Dữ liệu nhập                    | Kết quả khi hợp lệ                  | Trường hợp lỗi                                                         |
| -------------- | ------------------------------- | ----------------------------------- | ---------------------------------------------------------------------- |
| Xem suất chiếu | Chọn cách xếp 1 hoặc 2          | In danh sách suất đã xếp và số lượt | Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.                         |
| Thêm suất      | Mã, tên phim, giờ chiếu, số ghế | Thêm suất và in mã suất             | Mã suất trống hoặc đã có; tên phim trống; giờ sai; số ghế không hợp lệ |
| Đặt vé         | Mã suất và số vé từ 1 đến 10    | Trừ số ghế và in số ghế còn lại     | Số vé sai; không có suất; số vé nhiều hơn ghế còn                      |
| Thoát          | Chọn 4                          | In Tạm biệt! và kết thúc            | Không có                                                               |

Giờ chiếu phải đúng dạng HH:MM và nằm trong khoảng 08:00 đến 23:59. Số ghế khi thêm suất từ 0 đến 200

## 2. Luồng chương trình

- Tạo danh sách suất chiếu ban đầu bằng `make_shows()`
- In menu chính và nhận lựa chọn của người dùng
- Nếu chọn 1 thì hiện menu phụ. Chọn 1 để xếp theo giờ tăng dần, chọn 2 để xếp theo ghế trống giảm dần. Sau đó in danh sách và số lượt xếp
- Nếu chọn 2 thì nhập thông tin suất mới. Gọi `add_show()` để kiểm tra dữ liệu rồi thêm vào danh sách
- Nếu chọn 3 thì nhập mã suất và số vé. Gọi `book()` để kiểm tra rồi cập nhật số ghế
- Nếu chọn 4 thì in lời chào và dừng chương trình. Nếu nhập sai thì thông báo lỗi và quay lại menu

## 3. Hàm so sánh cho hai cách xếp

- Theo giờ: suất có giờ sớm hơn đứng trước. Nếu giờ bằng nhau thì mã suất theo thứ tự chữ cái đứng trước
- Theo ghế trống: suất có nhiều ghế trống hơn đứng trước. Nếu số ghế bằng nhau thì mã suất theo thứ tự chữ cái đứng trước

Hàm `stands_before(a, b)` kiểm tra suất a có đứng trước suất b hay không. Nếu không thì Bubble sort đổi chỗ hai suất liền kề

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

Các bước thực hiện:

1. Tạo một bản sao của danh sách để không làm thay đổi lịch gốc.
2. So sánh từng cặp suất liền kề.
3. Nếu sai thứ tự thì đổi chỗ và bật cờ `changed`
4. Kết thúc một lượt thì tăng số lượt.
5. Nếu cả lượt không có lần đổi chỗ nào thì dừng sớm

Lưu đồ dạng bước:

```text
Bắt đầu
   |
Sao chép danh sách, đặt số lượt = 0
   |
So sánh các cặp liền kề và đổi chỗ nếu sai
   |
Tăng số lượt, kiểm tra cờ changed
   |
Không đổi chỗ? ---- Có ----> Kết thúc
   |
  Không
   |
Còn lượt tiếp theo? -- Có --> So sánh tiếp
   |
  Không
   |
Kết thúc
```

Chạy tay theo giờ trên 5 suất mẫu:

| Lượt    | Danh sách mã sau lượt | Cờ có đổi chỗ |
| ------- | --------------------- | ------------- |
| Ban đầu | S1, S2, S3, S4, S5    | -             |
| 1       | S2, S3, S4, S1, S5    | Có            |
| 2       | S2, S4, S3, S1, S5    | Có            |
| 3       | S2, S4, S3, S1, S5    | Không         |

Ở lượt 3 danh sách không đổi chỗ, nghĩa là các suất đã đúng thứ tự. Chương trình vẫn tính lượt này vì cần thực hiện một lượt so sánh để biết chắc danh sách đã được xếp xong, sau đó cờ không đổi chỗ giúp dừng sớm
