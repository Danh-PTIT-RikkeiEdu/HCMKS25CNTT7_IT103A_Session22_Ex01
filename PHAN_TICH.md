# Phân tích và thiết kế: ghép sách dùng hết phiếu quà tặng Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sách | Không cần nhập | Danh sách sách kèm giá định dạng và Có n cuốn | Kho rỗng in Có 0 cuốn |
| 2. Tìm hai cuốn cho một phiếu | Giá trị phiếu (chuỗi số) | Cặp hai cuốn hoặc không có hai cuốn nào vừa đúng | Sai số tiền báo Số tiền phải là số nguyên từ 1000 đến 5000000 |
| 3. Tìm cho nhiều phiếu | Các giá trị cách bằng dấu chấm phẩy | Từng dòng kết quả theo đúng thứ tự nhập | Rỗng báo Chưa nhập phiếu nào; sai ở phiếu k báo Phiếu thứ k |
| 4. Thêm sách | Mã sách, tên sách, giá sách (chuỗi) | Đã thêm kèm mã, tên, giá | Sai mã, trùng mã, tên ngoài 1-40 ký tự, sai giá đều báo Lỗi và không thêm |
| 5. Thoát | Số 5 (chuỗi) | Kho có n cuốn. Tạm biệt! | Ngoài 1-5 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo danh sách 8 cuốn sách mẫu và tập hợp mã sách đang có.
2. Lặp hiển thị menu và xử lý lựa chọn 1 đến 5 bằng match case.
3. Thực hiện chức năng tương ứng; nếu gặp ValueError thì in Lỗi kèm thông báo và quay lại menu.
4. Chọn 5 để in tổng số cuốn trong kho, lời tạm biệt và dừng vòng lặp.

## 3. Các bước và lưu đồ của find_pair; chạy tay phiếu 200.000đ

Các bước:
- B1: Khởi tạo từ điển rỗng seen (lưu giá -> cuốn sách).
- B2: Duyệt từng cuốn sách trong books từ đầu đến cuối.
- B3: Tính số tiền còn thiếu need = voucher - giá cuốn hiện tại.
- B4: Kiểm tra need có trong seen chưa; nếu có thì trả về (seen[need], cuốn hiện tại).
- B5: Nếu chưa có thì ghi seen[giá cuốn hiện tại] = cuốn hiện tại rồi qua cuốn tiếp theo.
- B6: Duyệt hết không tìm thấy thì trả về None.

Lưu đồ:

    Bắt đầu -> seen = {} -> Duyệt từng cuốn book:
      -> need = voucher - gia -> need trong seen?
           -> Đúng -> Trả (seen[need], book)
           -> Sai -> seen[gia] = book -> sang cuốn tiếp theo
      -> Hết danh sách -> Trả None

Chạy tay với phiếu 200.000đ:

| Cuốn đang xét | Giá cần tìm | Đã có trong từ điển? | Từ điển sau bước |
|---|---|---|---|
| FH101 (65.000đ) | 135.000đ | Chưa | {65000: FH101} |
| FH102 (120.000đ) | 80.000đ | Chưa | {65000: FH101, 120000: FH102} |
| FH103 (85.000đ) | 115.000đ | Chưa | {65000: FH101, 120000: FH102, 85000: FH103} |
| FH104 (135.000đ) | 65.000đ | Có (FH101) -> Dừng | Trả (FH101, FH104) |

## 4. Tra trước, ghi sau; hai cuốn cùng giá

- Vì sao phải tra trước rồi mới ghi: xét phiếu 240.000đ khi kho chỉ có một cuốn FH102 giá 120.000đ. Nếu ghi trước (seen[120000] = FH102) rồi mới tra need = 240000 - 120000 = 120000 thì sẽ tìm thấy chính FH102 và ghép một cuốn với chính nó. Khi tra trước rồi mới ghi, ở lần gặp FH102 thì 120000 chưa có trong seen nên không bị ghép nhầm.
- Vì sao hai cuốn cùng giá vẫn tìm được: xét phiếu 170.000đ với FH103 và FH105 cùng giá 85.000đ. Lúc xét FH103, seen chưa có 85000 nên ghi seen[85000] = FH103. Tới FH105, tra 85000 thấy đã có FH103 nên ghép được cặp hợp lệ (FH103, FH105).

## 5. Số cặp của vét cạn và Big-O

- Số cặp vét cạn phải thử là n * (n - 1) / 2:
  - Với 8 cuốn: 8 * 7 / 2 = 28 cặp.
  - Với 200.000 cuốn: 200.000 * 199.999 / 2 = 19.999.900.000 cặp (gần 20 tỷ cặp).
- Độ phức tạp:
  - Vét cạn: thời gian O(n^2), bộ nhớ phụ O(1).
  - Bảng băm duyệt một lượt: thời gian O(n), bộ nhớ phụ O(n).

Nguồn đã đọc:
1. Google AI
