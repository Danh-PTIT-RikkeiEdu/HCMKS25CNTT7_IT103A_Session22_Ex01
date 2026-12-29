"""Chương trình menu dòng lệnh ghép sách theo phiếu quà tặng Fahasa. Chạy: python main.py"""

from phieu_qua import make_books, money, check_amount, find_pair, find_many, add_book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====")
    print("1. Xem sách")
    print("2. Tìm hai cuốn cho một phiếu")
    print("3. Tìm cho nhiều phiếu")
    print("4. Thêm sách")
    print("5. Thoát")


def show_pair(voucher, pair):
    """Có sẵn. In kết quả cho một phiếu."""
    if pair is None:
        print("Phiếu %s: không có hai cuốn nào vừa đúng" % money(voucher))
    else:
        print(
            "Phiếu %s: %s %s + %s %s"
            % (money(voucher), pair[0][0], pair[0][1], pair[1][0], pair[1][1])
        )


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    books = make_books()
    while True:
        show_menu()
        choice = input(">> Nhập lựa chọn của bạn (1-5):")
        
        match choice:
            case "1":
                if not books:
                    print("Hiện tại chưa có cuốn sách nào")
                    break
                
                n = len(books)
                i = 0
                for i in range(n):
                    print(f"{i+1}. {books[i][0]} | {books[i][1]} | {books[i][2]}")
                # for idx, item in enumerate(books):
                #     print(f"{idx+1}. {item[0]} | {item[1]} | {item[2]}")
                print(f"Có {i+1} cuốn sách")
            case "2":
                if not books:
                    print("Hiện tại chưa có cuốn sách nào")
                    break

                while True:
                    voucher_amount = input("Nhập giá trị phiếu: ")
                    try:
                        amount = check_amount(voucher_amount)
                        break
                    except ValueError as e:
                        print(f"Lỗi: {e}. Vui lòng nhập lại")
                        
                pair = find_pair(books, amount)
                show_pair(amount, pair)
            case "3":
                while True:
                    try:
                        vouchers_amount = input("Nhập giá các phiếu mua sách bạn có, cách bởi ';': ")
                        result = find_many(books, vouchers_amount)
                        break
                    except ValueError as e:
                        print(f"Lỗi: {e}")
                for i in range(len(result)):
                    show_pair(result[i][0], result[i][1])
            case "4":
                codes = []
                for i in range(len(books)):
                    codes.append(books[0])
               
                try:
                    code = input("Nhập mã sách (Bắt đầu bằng 'FH' và 3 số kèm theo): ")
                    name = input("Nhập tên sách (Từ 1 đến 40 ký tự): ")
                    price = input("Nhập giá sách (Từ 1000 VND đến 5 triệu VND): ")
                    add_book(books, codes, code, name, price)
                except ValueError as e:
                    print(f"Lỗi: {e}")
            case "5":
                print("Thoát chương trình")
                break
            case _:
                print("Vui lòng nhập đúng chức năng cho phép")


if __name__ == "__main__":
    main()
