SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]

def make_books():
    return [book.copy() for book in SAMPLE_BOOKS]

def find_book(books, book_id):
    book_id = book_id.strip().upper()

    for book in books:
        if book[0] == book_id:
            return book

    return None

def validate_positive_integer(value, field_name):
    try:
        number = int(value)

        if number <= 0 or str(number) != str(value).strip():
            return False, f"Lỗi: {field_name} phải là số nguyên dương"

        return True, number
    except (ValueError, TypeError):
        return False, f"Lỗi: {field_name} phải là số nguyên dương"

def get_inventory_summary(books):
    total_books = len(books)
    total_quantity = sum(book[2] for book in books)
    total_value = sum(book[2] * book[3] for book in books)

    return total_books, total_quantity, total_value

def get_top_books(books, limit=3):
    return sorted(books, key=lambda book: -book[2])[:limit]

def add_book(books, book_id, name=None, price=None, quantity=None):
    book_id = book_id.strip().upper() if isinstance(book_id, str) else ""

    if not book_id:
        return False, "Lỗi: Mã sách không được để trống"

    if find_book(books, book_id):
        return False, "Lỗi: Mã sách đã tồn tại"

    if not isinstance(name, str) or not name.strip():
        return False, "Lỗi: Tên sách không được để trống"

    valid_price, price_result = validate_positive_integer(
        price, "Giá bán"
    )

    if not valid_price:
        return False, price_result

    valid_quantity, quantity_result = validate_positive_integer(
        quantity, "Số lượng"
    )

    if not valid_quantity:
        return False, quantity_result

    books.append([
        book_id,
        name.strip(),
        quantity_result,
        price_result
    ])

    return True, f"Đã thêm sách mới {book_id}. Kho có {len(books)} đầu sách."

def import_book(books, book_id, quantity):
    book_id = book_id.strip().upper() if isinstance(book_id, str) else ""

    book = find_book(books, book_id)

    if book is None:
        return False, f"Lỗi: Mã sách {book_id} không có trong kho"

    valid, result = validate_positive_integer(quantity, "Số lượng")

    if not valid:
        return False, result

    book[2] += result

    return True, f"Đã cộng thêm sách. Tồn mới: {book[2]}."

def sell_book(books, book_id, quantity):
    book_id = book_id.strip().upper() if isinstance(book_id, str) else ""

    book = find_book(books, book_id)

    if book is None:
        return False, f"Lỗi: Mã sách {book_id} không có trong kho"

    valid, result = validate_positive_integer(quantity, "Số lượng")

    if not valid:
        return False, result

    if result > book[2]:
        return False, f"Lỗi: Không đủ sách: còn {book[2]} cuốn"

    book[2] -= result

    return True, f"Đã bán thành công. Số cuốn còn lại: {book[2]}."