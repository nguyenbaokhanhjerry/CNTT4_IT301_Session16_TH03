"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ; lỗi in Lỗi."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")
                mode_choice = input("Xếp theo (1-2): ").strip()
                if mode_choice not in ("1", "2"):
                    print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                    continue
                mode = "gio" if mode_choice == "1" else "ghe"
                rows, passes = sort_shows(shows, mode)
                for show in rows:
                    seat_text = "Hết vé" if show[3] == 0 else f"{show[3]} ghế trống"
                    print(f"{show[0]} | {show[2]} | {show[1]} | {seat_text}")
                print(f"(xếp xong sau {passes} lượt)")
            case "2":
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time_text = input("Giờ chiếu (HH:MM): ")
                seats_text = input("Số ghế trống: ")
                try:
                    new_code = add_show(shows, code, film, time_text, seats_text)
                    print(f"Đã thêm suất {new_code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                code = input("Mã suất: ")
                qty = input("Số vé: ")
                try:
                    remaining = book(shows, code, qty)
                    print(f"Đặt vé thành công. Còn {remaining} ghế")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
