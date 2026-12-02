from kho_sach import (
    make_books,
    find_book,
    get_inventory_summary,
    get_top_books,
    add_book,
    import_book,
    sell_book,
    validate_positive_integer
)


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def show_menu():
    print("\n===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_inventory(books):
    print("\nDANH SÁCH KHO SÁCH")

    if not books:
        print("Kho sách hiện đang trống.")
    else:
        for index, book in enumerate(books, 1):
            print(
                f"{index}. {book[0]} | {book[1]} | "
                f"tồn {book[2]} | {format_money(book[3])}"
            )

    total_books, total_quantity, total_value = get_inventory_summary(books)

    print(
        f"Tổng: {total_books} đầu sách, "
        f"{total_quantity} cuốn, trị giá {format_money(total_value)}"
    )


def handle_import(books):
    book_id = input("Mã sách: ").strip().upper()

    book = find_book(books, book_id)

    if book:
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")

        quantity = input("Số lượng nhập thêm: ")

        success, message = import_book(books, book_id, quantity)
        print(message)

    else:
        name = input("Tên sách: ")
        price = input("Giá bán (đồng): ")

        valid_price, result = validate_positive_integer(price, "Giá bán")

        if not valid_price:
            print(result)
            return

        quantity = input("Số lượng nhập: ")

        success, message = add_book(
            books,
            book_id,
            name,
            price,
            quantity
        )

        print(message)


def handle_sell(books):
    book_id = input("Mã sách: ").strip().upper()
    quantity = input("Số lượng bán: ")

    success, message = sell_book(books, book_id, quantity)

    print(message)


def show_top_books(books):
    print("\nTop 3 sách tồn nhiều nhất:")

    top_books = get_top_books(books)

    for index, book in enumerate(top_books, 1):
        print(
            f"{index}. {book[0]} | {book[1]} | "
            f"tồn {book[2]} | {format_money(book[3])}"
        )


def main():
    books = make_books()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_inventory(books)

        elif choice == "2":
            handle_import(books)

        elif choice == "3":
            handle_sell(books)

        elif choice == "4":
            show_top_books(books)

        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()