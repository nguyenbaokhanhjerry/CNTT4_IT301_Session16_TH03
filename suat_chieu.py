"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = str(text).strip()
    if len(time_text) != 5 or time_text[2] != ":" or not time_text[:2].isdigit() or not time_text[3:].isdigit():
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(time_text[:2])
    minute = int(time_text[3:])
    if hour < 8 or hour > 23 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    show_code = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == show_code:
            return show
    raise ValueError(f"Không có suất {show_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    show_code = str(code).strip().upper()
    if not show_code or any(show[0].upper() == show_code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")
    film_name = str(film).strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")
    show_time = check_time(time_text)
    try:
        seats = int(str(seats_text).strip())
    except (ValueError, TypeError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if str(seats) != str(seats_text).strip() or seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([show_code, film_name, show_time, seats])
    return show_code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ."""
    result = [show[:] for show in shows]
    if not result:
        return result, 0

    def stands_before(a, b):
        if mode == "gio":
            return (a[2], a[0].upper()) <= (b[2], b[0].upper())
        return (-a[3], a[0].upper()) <= (-b[3], b[0].upper())

    passes = 0
    for i in range(len(result) - 1):
        changed = False
        for j in range(len(result) - 1 - i):
            if not stands_before(result[j], result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]
                changed = True
        passes += 1
        if not changed:
            break
    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    try:
        qty = int(str(qty_text).strip())
    except (ValueError, TypeError):
        raise ValueError("Số vé phải từ 1 đến 10")
    if str(qty) != str(qty_text).strip() or qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    show = find_show(shows, code)
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
