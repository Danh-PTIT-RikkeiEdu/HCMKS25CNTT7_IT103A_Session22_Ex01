"""Ghép hai cuốn sách dùng hết phiếu quà tặng của Nhà sách Fahasa: bảng băm duyệt một lượt."""


def make_books():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, giá) theo thứ tự nhập kho, CHƯA xếp theo giá."""
    return [("FH101", "Dế Mèn phiêu lưu ký", 65000), ("FH102", "Tuổi thơ dữ dội", 120000), ("FH103", "Số đỏ", 85000),
            ("FH104", "Đất rừng phương Nam", 135000), ("FH105", "Truyện Kiều", 85000), ("FH106", "Nhật ký trong tù", 50000),
            ("FH107", "Vợ nhặt", 45000), ("FH108", "Lão Hạc", 115000)]


def money(value):
    """Có sẵn. 120000 -> "120.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Có sẵn. Số tiền là số nguyên từ 1000 đến 5000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1000 <= int(t) <= 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 5000000")
    return int(t)


def find_pair(books, voucher):
    """Hai cuốn KHÁC NHAU có tổng giá đúng bằng voucher: trả (cuốn đứng trước, cuốn đứng sau) hoặc None. Duyệt books một lượt, dùng từ điển."""
    seen = {}
    n = len(books)
    for i in range(n):
        need = voucher - books[i][2]
        if need in seen:
            return seen[need], books[i]
        seen[books[i][2]] = books[i]
    return None


def find_many(books, text: str):
    """text dạng "200000; 170000": trả list (voucher, cặp hoặc None) theo thứ tự nhập. Rỗng thì báo lỗi; phiếu thứ k sai thì báo kèm số thứ tự."""
    if not text.strip():
        raise ValueError("Chưa có mã phiếu nào")
    result = []
    errors = []
    vouchers = text.split(";")
    
    for i in range(len(vouchers)):
        try:
            amount = check_amount(vouchers[i].strip())
        except ValueError as e:
            errors.append(f"Phiếu thứ {i+1}. {vouchers[i]}: {e}")
            continue
        if not errors:
            
            pair = find_pair(books, amount)
            result.append((amount, pair))
    if errors:
        raise ValueError("\n".join(errors))
    return result
        

def add_book(books: list, codes, code, name, price_text):
    """Thêm sách vào cuối books; codes là tập mã đang có (cập nhật luôn). Trả bộ (mã, tên, giá) đã thêm."""
    if code in codes:
        raise ValueError(f"Mã {code} đã tồn tại vui lòng nhập mã khác")
    valid_code = check_code(code)
   
    if len(name) > 40:
        raise ValueError(f"Tên từ 1 đến 40 ký tự")
    
    valid_price = check_amount(price_text)
    
    result = (valid_code, name, valid_price)
    books.append(result)
    return result
    
    
def check_code(code: str):
    valid_code = code.strip().upper()
    if not (valid_code.startswith("FH") and len(valid_code) == 5 and valid_code[2:].isdigit):
        raise ValueError("Mã không đúng định dạng")
    return valid_code
