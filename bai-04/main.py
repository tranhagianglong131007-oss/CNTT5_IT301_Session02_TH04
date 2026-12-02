"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    idx = 0
    while idx < len(rows):
        print(f"{idx + 1}. {format_staff(rows[idx])}")
        idx += 1


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()

    match sub_choice:
        case "1":
            print_rows(staff)
        case "2":
            print_rows(ranking(staff))
        case _:
            print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()

    match sub_choice:
        case "1":
            code = input("Mã nhân viên: ")
            amount_text = input("Doanh số đơn mới (triệu): ")
            try:
                updated = add_sales(staff, code, amount_text)
                print(f"Đã cập nhật: {format_staff(updated)}.")
            except ValueError as err:
                print(f"Lỗi: {err}.")
        case "2":
            code = input("Mã nhân viên: ")
            try:
                removed = remove_staff(staff, code)
                print(f"Đã xóa {removed[0]} - {removed[1]}. Còn {len(staff)} nhân viên.")
            except ValueError as err:
                print(f"Lỗi: {err}.")
        case _:
            print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()

    match sub_choice:
        case "1":
            threshold_text = input("Ngưỡng KPI (triệu): ")
            try:
                passed = count_kpi(staff, threshold_text)
                threshold = int(threshold_text.strip())
                print(f"Đạt KPI {threshold} triệu: {passed}/{len(staff)} nhân viên.")
            except ValueError as err:
                print(f"Lỗi: {err}.")
        case "2":
            avg = average_sales(staff)
            formatted_avg = f"{avg:.1f}".replace(".", ",")
            print(f"Doanh số trung bình: {formatted_avg} triệu.")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                view_menu(staff)
            case "2":
                update_menu(staff)
            case "3":
                if not staff:
                    print(EMPTY)
                else:
                    best, worst = best_and_worst(staff)
                    print(f"Cao nhất: {format_staff(best)}")
                    print(f"Thấp nhất: {format_staff(worst)}")
            case "4":
                stats_menu(staff)
            case "5":
                print("Đã chốt bảng doanh số. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()