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
    parts = text.split(";")
    clean_parts = []
    for i in range(len(parts)):
        p = parts[i].strip()
        if p != "":
            clean_parts.append(p)
    if not clean_parts:
        raise ValueError("Chưa nhập phiếu nào")

    result = []
    for i in range(len(clean_parts)):
        try:
            amount = check_amount(clean_parts[i])
        except ValueError as e:
            raise ValueError(f"Phiếu thứ {i + 1}: {e}")
        pair = find_pair(books, amount)
        result.append((amount, pair))
    return result


def check_code(code: str):
    """Kiểm tra mã sách dạng FH và 3 chữ số; trả mã viết hoa."""
    valid_code = code.strip().upper()
    if not (valid_code.startswith("FH") and len(valid_code) == 5 and valid_code[2:].isdigit()):
        raise ValueError("Mã sách phải có dạng FH và 3 chữ số")
    return valid_code


def add_book(books: list, codes, code, name, price_text):
    """Thêm sách vào cuối books; codes là tập mã đang có (cập nhật luôn). Trả bộ (mã, tên, giá) đã thêm."""
    valid_code = check_code(code)
    if valid_code in codes:
        raise ValueError(f"Mã sách đã có: {valid_code}")
    clean_name = name.strip()
    if len(clean_name) < 1 or len(clean_name) > 40:
        raise ValueError("Tên sách phải có từ 1 đến 40 ký tự")
    valid_price = check_amount(price_text)

    result = (valid_code, clean_name, valid_price)
    books.append(result)
    codes.add(valid_code)
    return result
